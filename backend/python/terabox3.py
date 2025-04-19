import re
import requests
import base64
import random
import time
import logging
from typing import Dict, List, Any, Optional, Union
from urllib.parse import quote
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger('terabox3')

# Default headers for all requests
headers: Dict[str, str] = {
    'user-agent': 'Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0.0.0 Mobile Safari/537.36',
    'accept': 'application/json, text/plain, */*',
    'accept-language': 'en-US,en;q=0.9',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-origin'
}

# Request timeout in seconds
REQUEST_TIMEOUT = 10

# Configure retry strategy
def create_session() -> requests.Session:
    """Create a session with retry strategy"""
    session = requests.Session()
    retry_strategy = Retry(
        total=3,
        backoff_factor=0.5,
        status_forcelist=[429, 500, 502, 503, 504],
        allowed_methods=["GET", "POST"]
    )
    adapter = HTTPAdapter(max_retries=retry_strategy)
    session.mount("http://", adapter)
    session.mount("https://", adapter)
    return session

class TeraboxFile:
    """Class to handle Terabox file operations with improved error handling and performance"""

    #--> Initialization (requests, headers, and result)
    def __init__(self) -> None:
        # Create a session with retry strategy
        self.r: requests.Session = create_session()
        self.headers: Dict[str, str] = headers.copy()
        self.result: Dict[str, Any] = {
            'status': 'failed', 
            'sign': '', 
            'timestamp': '', 
            'shareid': '', 
            'uk': '', 
            'list': []
        }
        self.short_url: str = ''
        
        # Cache for API responses
        self._cache: Dict[str, Any] = {}

    #--> Main control (get short_url, init authorization, and get root file)
    def search(self, url: str) -> None:
        """Main method to search for files in a Terabox link
        
        Args:
            url: The Terabox URL to search
        """
        try:
            # Check if URL is already in cache
            if url in self._cache:
                logger.info(f"Using cached result for URL: {url}")
                self.result = self._cache[url]
                return
                
            start_time = time.time()
            logger.info(f"Processing URL: {url}")
            
            # Get the short URL from the redirect
            try:
                req = self.r.get(url, headers=self.headers, allow_redirects=True, timeout=REQUEST_TIMEOUT)
                req.raise_for_status()
                
                # Extract short URL from the redirected URL
                match = re.search(r'surl=([^ &]+)', str(req.url))
                if not match:
                    logger.error(f"Failed to extract short URL from: {req.url}")
                    self.result['message'] = "Invalid Terabox URL format"
                    return
                    
                self.short_url = match.group(1)
                logger.info(f"Extracted short URL: {self.short_url}")
                
            except requests.RequestException as e:
                logger.error(f"Request error while accessing URL: {e}")
                self.result['message'] = f"Connection error: {str(e)}"
                return
            
            # Get file information and sign
            self.getMainFile()
            self.getSign()
            
            # Cache successful results
            if self.result['status'] == 'success':
                self._cache[url] = self.result.copy()
                
            logger.info(f"Completed processing URL in {time.time() - start_time:.2f} seconds")
            
        except Exception as e:
            logger.error(f"Unexpected error in search: {str(e)}")
            self.result['message'] = f"Error: {str(e)}"

    #--> Get sign & timestamp from 'https://terabox.hnn.workers.dev/'
    def getSign(self) -> None:
        """Get sign and timestamp from the Terabox API
        
        This method fetches authentication parameters needed for download links
        """
        api = 'https://terabox.hnn.workers.dev/api/get-info'
        post_url = f'{api}?shorturl={self.short_url}&pwd='
        
        # Cache key for this request
        cache_key = f"sign_{self.short_url}"
        
        # Check if we have a cached result
        if cache_key in self._cache:
            cached_data = self._cache[cache_key]
            # Check if cache is still valid (less than 5 minutes old)
            if cached_data.get('timestamp_cached', 0) > time.time() - 300:
                logger.info(f"Using cached sign data for: {self.short_url}")
                self.result['sign'] = cached_data.get('sign', '')
                self.result['timestamp'] = cached_data.get('timestamp', '')
                if self.result['sign'] and self.result['timestamp']:
                    self.result['status'] = 'success'
                    return
        
        # Custom headers for this specific API
        headers_post: Dict[str, str] = {
            'accept-language': 'en-US,en;q=0.9,id;q=0.8',
            'referer': 'https://terabox.hnn.workers.dev/',
            'sec-fetch-mode': 'cors',
            'sec-fetch-site': 'same-origin',
            'user-agent': 'Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/134.0.0.0 Mobile Safari/537.36',
        }
        
        try:
            # Use a session with retry strategy
            r = create_session()
            start_time = time.time()
            
            # Make the request with timeout
            response = r.get(
                post_url, 
                headers=headers_post, 
                allow_redirects=True,
                timeout=REQUEST_TIMEOUT
            )
            response.raise_for_status()
            
            # Parse the JSON response
            pos = response.json()
            
            if pos.get('ok'):
                self.result['sign'] = pos.get('sign', '')
                self.result['timestamp'] = pos.get('timestamp', '')
                self.result['status'] = 'success'
                
                # Cache the result
                self._cache[cache_key] = {
                    'sign': pos.get('sign', ''),
                    'timestamp': pos.get('timestamp', ''),
                    'timestamp_cached': time.time()
                }
                
                logger.info(f"Successfully got sign data in {time.time() - start_time:.2f} seconds")
            else:
                logger.warning(f"API returned unsuccessful response: {pos}")
                self.result['status'] = 'failed'
                self.result['message'] = pos.get('message', 'Failed to get sign data')
                
            # Close the session
            r.close()
            
        except requests.RequestException as e:
            logger.error(f"Request error in getSign: {str(e)}")
            self.result['status'] = 'failed'
            self.result['message'] = f"Connection error: {str(e)}"
        except ValueError as e:
            logger.error(f"JSON parsing error in getSign: {str(e)}")
            self.result['status'] = 'failed'
            self.result['message'] = "Invalid response from server"
        except Exception as e:
            logger.error(f"Unexpected error in getSign: {str(e)}")
            self.result['status'] = 'failed'
            self.result['message'] = f"Error: {str(e)}"

    #--> Get payload (root / top layer / overall data) and init packing file information
    def getMainFile(self) -> None:
        """Get the main file information from Terabox API
        
        This method fetches the root directory information and processes it
        """
        # Cache key for this request
        cache_key = f"main_file_{self.short_url}"
        
        # Check if we have a cached result
        if cache_key in self._cache:
            cached_data = self._cache[cache_key]
            # Check if cache is still valid (less than 10 minutes old)
            if cached_data.get('timestamp_cached', 0) > time.time() - 600:
                logger.info(f"Using cached main file data for: {self.short_url}")
                self.result['shareid'] = cached_data.get('shareid', '')
                self.result['uk'] = cached_data.get('uk', '')
                self.result['list'] = cached_data.get('list', [])
                return
        
        try:
            start_time = time.time()
            url = f'https://www.terabox.com/api/shorturlinfo?app_id=250528&shorturl=1{self.short_url}&root=1'
            
            # Make the request with timeout
            response = self.r.get(
                url, 
                headers=self.headers, 
                cookies={'cookie': ''},
                timeout=REQUEST_TIMEOUT
            )
            response.raise_for_status()
            
            # Parse the JSON response
            req = response.json()
            
            # Process the file data
            all_file = self.packData(req, self.short_url)
            
            if len(all_file):
                self.result['shareid'] = req.get('shareid', '')
                self.result['uk'] = req.get('uk', '')
                self.result['list'] = all_file
                
                # Cache the result
                self._cache[cache_key] = {
                    'shareid': req.get('shareid', ''),
                    'uk': req.get('uk', ''),
                    'list': all_file,
                    'timestamp_cached': time.time()
                }
                
                logger.info(f"Successfully got main file data in {time.time() - start_time:.2f} seconds")
            else:
                logger.warning("No files found in the response")
                self.result['message'] = "No files found"
                
        except requests.RequestException as e:
            logger.error(f"Request error in getMainFile: {str(e)}")
            self.result['message'] = f"Connection error: {str(e)}"
        except ValueError as e:
            logger.error(f"JSON parsing error in getMainFile: {str(e)}")
            self.result['message'] = "Invalid response from server"
        except KeyError as e:
            logger.error(f"Missing key in response: {str(e)}")
            self.result['message'] = "Invalid response format from server"
        except Exception as e:
            logger.error(f"Unexpected error in getMainFile: {str(e)}")
            self.result['message'] = f"Error: {str(e)}"

    #--> Get child file data recursively (if any) and init packing file information
    def getChildFile(self, short_url: str, path: str = '', root: str = '0') -> List[Dict[str, Any]]:
        """Get child file data recursively
        
        Args:
            short_url: The short URL of the Terabox link
            path: Path to the directory
            root: Root flag
            
        Returns:
            List of file information dictionaries
        """
        # Cache key for this request
        cache_key = f"child_file_{short_url}_{path}_{root}"
        
        # Check if we have a cached result
        if cache_key in self._cache:
            cached_data = self._cache[cache_key]
            # Check if cache is still valid (less than 10 minutes old)
            if cached_data.get('timestamp_cached', 0) > time.time() - 600:
                logger.info(f"Using cached child file data for: {path}")
                return cached_data.get('files', [])
        
        try:
            # Prepare parameters and URL
            params = {
                'app_id': '250528', 
                'shorturl': short_url, 
                'root': root, 
                'dir': path
            }
            url = 'https://www.terabox.com/share/list?' + '&'.join([f'{a}={b}' for a, b in params.items()])
            
            # Make the request with timeout
            response = self.r.get(
                url, 
                headers=self.headers, 
                cookies={'cookie': ''},
                timeout=REQUEST_TIMEOUT
            )
            response.raise_for_status()
            
            # Parse the JSON response
            req = response.json()
            
            # Process the file data
            files = self.packData(req, short_url)
            
            # Cache the result
            self._cache[cache_key] = {
                'files': files,
                'timestamp_cached': time.time()
            }
            
            return files
            
        except requests.RequestException as e:
            logger.error(f"Request error in getChildFile for {path}: {str(e)}")
            return []
        except ValueError as e:
            logger.error(f"JSON parsing error in getChildFile for {path}: {str(e)}")
            return []
        except Exception as e:
            logger.error(f"Unexpected error in getChildFile for {path}: {str(e)}")
            return []

    #--> Pack each file information
    def packData(self, req: Dict[str, Any], short_url: str) -> List[Dict[str, Any]]:
        """Process and format file information from API response
        
        Args:
            req: The API response dictionary
            short_url: The short URL of the Terabox link
            
        Returns:
            List of processed file information dictionaries
        """
        try:
            # Get the list of files from the response
            file_list = req.get('list', [])
            
            if not file_list:
                logger.warning("Empty file list in API response")
                return []
            
            # Process each file
            all_file = []
            for item in file_list:
                try:
                    # Check if item is a directory
                    is_dir = bool(int(item.get('isdir', 0)))
                    
                    # Create file info dictionary
                    file_info = {
                        'is_dir': is_dir,
                        'path': item.get('path', ''),
                        'fs_id': item.get('fs_id', ''),
                        'name': item.get('server_filename', 'Unnamed'),
                        'type': 'other' if is_dir else self.checkFileType(item.get('server_filename', '')),
                        'size': '' if is_dir else item.get('size', 0),
                        'image': '' if is_dir else item.get('thumbs', {}).get('url3', ''),
                    }
                    
                    # Get child files if this is a directory
                    if is_dir:
                        file_info['list'] = self.getChildFile(short_url, item.get('path', ''), '0')
                    else:
                        file_info['list'] = []
                        
                    all_file.append(file_info)
                    
                except Exception as e:
                    logger.error(f"Error processing file item: {str(e)}")
                    continue
                    
            return all_file
            
        except Exception as e:
            logger.error(f"Error in packData: {str(e)}")
            return []

    # Check Format File
    def checkFileType(self, name: str) -> str:
        """Determine the file type based on extension
        
        Args:
            name: Filename to check
            
        Returns:
            File type category as string
        """
        # File extension mappings
        file_types = {
            'video': ['.mp4', '.mov', '.m4v', '.mkv', '.asf', '.avi', '.wmv', '.m2ts', '.3g2', '.webm', '.flv'],
            'image': ['.jpg', '.jpeg', '.png', '.gif', '.webp', '.svg', '.bmp', '.tiff'],
            'file': ['.pdf', '.docx', '.doc', '.xlsx', '.xls', '.pptx', '.ppt', '.txt', '.zip', '.rar', '.7z', '.tar', '.gz']
        }
        
        # Convert name to lowercase for case-insensitive matching
        name = name.lower()
        
        # Check each file type category
        for type_name, extensions in file_types.items():
            if any(name.endswith(ext) for ext in extensions):
                return type_name
                
        # Default file type
        return 'other'

class TeraboxLink:
    """Class to handle Terabox download link generation with improved performance"""

    #--> Initialization (requests, headers, payload, and result)
    def __init__(self, shareid: str, uk: str, sign: str, timestamp: str, fs_id: str) -> None:
        """Initialize the TeraboxLink class
        
        Args:
            shareid: Share ID of the file
            uk: User ID
            sign: Sign parameter for authentication
            timestamp: Timestamp for authentication
            fs_id: File system ID of the target file
        """
        self.domain: str = 'https://terabox.hnn.workers.dev/'
        self.api: str = f'{self.domain}api'

        # Create a session with retry strategy
        self.r: requests.Session = create_session()
        
        # Set headers
        self.headers: Dict[str, str] = {
            'accept-language': 'en-US,en;q=0.9,id;q=0.8',
            'referer': self.domain,
            'sec-fetch-mode': 'cors',
            'sec-fetch-site': 'same-origin',
            'user-agent': 'Mozilla/5.0 (Linux; Android 6.0; Nexus 5 Build/MRA58N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/134.0.0.0 Mobile Safari/537.36',
        }
        
        # Initialize result
        self.result: Dict[str, Any] = {'status': 'failed', 'download_link': {}}

        # Set parameters
        self.params: Dict[str, str] = {
            'shareid': str(shareid),
            'uk': str(uk),
            'sign': str(sign),
            'timestamp': str(timestamp),
            'fs_id': str(fs_id),
        }
        
        # Cache for API responses
        self._cache: Dict[str, Any] = {}
        
        # List of domains for URL wrapping
        self.base_urls = [
            'plain-grass-58b2.comprehensiveaquamarine',
            'royal-block-6609.ninnetta7875',
            'bold-hall-f23e.7rochelle',
            'winter-thunder-0360.belitawhite',
            'fragrant-term-0df9.elviraeducational',
            'purple-glitter-924b.miguelalocal'
        ]

    #--> Generate download link
    def generate(self) -> None:
        """Generate download links for the file
        
        This method fetches download links from multiple APIs and formats them
        """
        # Create a cache key based on parameters
        cache_key = f"link_{self.params['shareid']}_{self.params['fs_id']}"
        
        # Check if we have a cached result
        if cache_key in self._cache:
            cached_data = self._cache[cache_key]
            # Check if cache is still valid (less than 5 minutes old)
            if cached_data.get('timestamp_cached', 0) > time.time() - 300:
                logger.info(f"Using cached download links")
                self.result = cached_data.get('result', {'status': 'failed', 'download_link': {}})
                return
        
        params = self.params
        start_time = time.time()
        
        # Track successful links
        successful_links = 0
        
        #--> download link 1
        try:
            url_1 = f'{self.api}/get-download'
            logger.info(f"Fetching download link 1 from {url_1}")
            
            response = self.r.post(
                url_1, 
                json=params, 
                headers=self.headers, 
                allow_redirects=True,
                timeout=REQUEST_TIMEOUT
            )
            response.raise_for_status()
            
            pos_1 = response.json()
            
            if 'downloadLink' in pos_1:
                self.result['download_link'].update({'url_1': pos_1['downloadLink']})
                successful_links += 1
                logger.info("Successfully got download link 1")
            else:
                logger.warning(f"Missing downloadLink in response: {pos_1}")
                
        except requests.RequestException as e:
            logger.error(f"Request error for download link 1: {str(e)}")
        except ValueError as e:
            logger.error(f"JSON parsing error for download link 1: {str(e)}")
        except Exception as e:
            logger.error(f"Unexpected error for download link 1: {str(e)}")

        #--> download link 2
        try:
            url_2 = f'{self.api}/get-downloadp'
            logger.info(f"Fetching download link 2 from {url_2}")
            
            response = self.r.post(
                url_2, 
                json=params, 
                headers=self.headers, 
                allow_redirects=True,
                timeout=REQUEST_TIMEOUT
            )
            response.raise_for_status()
            
            pos_2 = response.json()
            
            if 'downloadLink' in pos_2:
                wrapped_url = self.wrap_url(pos_2['downloadLink'])
                self.result['download_link'].update({'url_2': wrapped_url})
                successful_links += 1
                logger.info("Successfully got download link 2")
            else:
                logger.warning(f"Missing downloadLink in response: {pos_2}")
                
        except requests.RequestException as e:
            logger.error(f"Request error for download link 2: {str(e)}")
        except ValueError as e:
            logger.error(f"JSON parsing error for download link 2: {str(e)}")
        except Exception as e:
            logger.error(f"Unexpected error for download link 2: {str(e)}")

        # Update status based on successful links
        if successful_links > 0:
            self.result['status'] = 'success'
            
            # Cache the result
            self._cache[cache_key] = {
                'result': self.result.copy(),
                'timestamp_cached': time.time()
            }
            
            logger.info(f"Generated {successful_links} download links in {time.time() - start_time:.2f} seconds")
        else:
            logger.error("Failed to generate any download links")
            self.result['message'] = "Failed to generate download links"

        # Close the session
        self.r.close()
    
    #--> Wrap the original URL with base64 encoding
    def wrap_url(self, original_url: str) -> str:
        """Wrap the original URL with base64 encoding for better delivery
        
        Args:
            original_url: The original download URL
            
        Returns:
            Wrapped URL with base64 encoding
        """
        try:
            # Select a random base URL
            selected_base = random.choice(self.base_urls)
            
            # URL encode the original URL
            quoted_url = quote(original_url, safe='')
            
            # Base64 encode the quoted URL
            b64_encoded = base64.urlsafe_b64encode(quoted_url.encode()).decode()
            
            # Create the wrapped URL
            wrapped_url = f'https://{selected_base}.workers.dev/?url={b64_encoded}'
            
            return wrapped_url
            
        except Exception as e:
            logger.error(f"Error wrapping URL: {str(e)}")
            # Return the original URL if wrapping fails
            return original_url

class Test():

    def __init__(self) -> None:
        pass

    def file(self) -> None:

        # url = 'https://1024terabox.com/s/1eBHBOzcEI-VpUGA_xIcGQg' #-> Test File Besar
        url = 'https://dm.terabox.com/indonesian/sharing/link?surl=KKG3LQ7jaT733og97CBcGg' #-> Test File All Format (Video, Gambar)
        # url = 'https://www.terabox.com/wap/share/filelist?surl=cmi8P-_NCAHAzxj7MtzZAw' #-> Test File (Zip)

        TF = TeraboxFile()
        TF.search(url)

        print(TF.result)
        open('backend/json/test_file.json', 'w', encoding='utf-8').write(str(TF.result))

    def link(self) -> None:

        #--> Standard
        fs_id     = '854989261567890'
        uk        = '4400994387999'
        shareid   = '21362218376'

        #--> Fatal
        timestamp = '1744108146'
        sign      = '19c818a0e01ad8d0131cadfe6892bc73620fbaf7'

        TL = TeraboxLink(shareid, uk, sign, timestamp, fs_id)
        TL.generate()

        print(TL.result)
        open('backend/json/test_link.json', 'w', encoding='utf-8').write(str(TL.result))

if __name__ == '__main__':

    T = Test()
    # T.file()
    # T.link()

# [ Reference ]
# https://terabox.hnn.workers.dev/
# https://github.com/NamasteIndia/Terabox-Downloader-2023