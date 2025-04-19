#--> Standard module & library
import json
import time
from functools import wraps
from typing import Dict, Any, List, Union, Optional, Callable

#--> Flask
from flask import Flask, Response, request, jsonify
from flask_cors import CORS
from werkzeug.exceptions import BadRequest

#--> Local module
from python.terabox1 import TeraboxFile as TF1, TeraboxLink as TL1
from python.terabox2 import TeraboxFile as TF2, TeraboxLink as TL2, TeraboxSession as TS
from python.terabox3 import TeraboxFile as TF3, TeraboxLink as TL3

# Initialize Flask app
app = Flask(import_name=__name__)
CORS(app=app)

#--> Global Variables
default_mode = 3
config: Dict[str, Any] = {
    'status'  : 'failed',
    'message' : 'cookie terabox nya invalid bos, coba lapor ke dapunta',
    'mode'    : default_mode,
    'cookie'  : ''
}

# Simple in-memory cache with expiration
cache: Dict[str, Dict[str, Any]] = {}
cache_expiry: Dict[str, float] = {}
CACHE_DURATION = 300  # 5 minutes

#--> Helper functions
def validate_request_data(required_keys: List[str]) -> Callable:
    """Decorator to validate request data contains required keys"""
    def decorator(f: Callable) -> Callable:
        @wraps(f)
        def wrapper(*args, **kwargs) -> Any:
            try:
                data = request.get_json()
                if not data:
                    return jsonify({
                        'status': 'failed',
                        'message': 'Invalid JSON data in request'
                    }), 400
                
                missing_keys = [key for key in required_keys if key not in data]
                if missing_keys:
                    return jsonify({
                        'status': 'failed',
                        'message': f'Missing required parameters: {missing_keys}'
                    }), 400
                    
                return f(*args, **kwargs)
            except BadRequest:
                return jsonify({
                    'status': 'failed',
                    'message': 'Invalid JSON format in request'
                }), 400
        return wrapper
    return decorator

def get_from_cache(key: str) -> Optional[Dict[str, Any]]:
    """Get data from cache if it exists and is not expired"""
    if key in cache and time.time() < cache_expiry[key]:
        return cache[key]
    return None

def set_in_cache(key: str, data: Dict[str, Any], duration: int = CACHE_DURATION) -> None:
    """Store data in cache with expiration time"""
    cache[key] = data
    cache_expiry[key] = time.time() + duration

def json_response(data: Dict[str, Any], status_code: int = 200) -> Response:
    """Create a standardized JSON response"""
    return Response(
        response=json.dumps(obj=data, sort_keys=False),
        status=status_code,
        mimetype='application/json'
    )

#--> Main
@app.route(rule='/')
def stream() -> Response:
    response: Dict[str, Any] = {
        'status'  : 'success',
        'service' : [
            {
                'method'   : 'GET',
                'endpoint' : 'get_config',
                'url'      : f'{request.url_root}get_config',
                'params'   : [],
                'response' : ['status', 'message', 'mode', 'cookie']
            },
            {
                'method'   : 'POST',
                'endpoint' : 'generate_file',
                'url'      : f'{request.url_root}generate_file',
                'params'   : ['mode', 'url'],
                'response' : ['status', 'js_token', 'browser_id', 'cookie', 'sign', 'timestamp', 'shareid', 'uk', 'list']
            },
            {
                'method'   : 'POST',
                'endpoint' : 'generate_link',
                'url'      : f'{request.url_root}generate_link',
                'params'   : {
                    'mode1' : ['mode', 'js_token', 'cookie', 'sign', 'timestamp', 'shareid', 'uk', 'fs_id'],
                    'mode2' : ['mode', 'url'],
                    'mode3' : ['mode', 'shareid', 'uk', 'sign', 'timestamp', 'fs_id'],
                },
                'response' : ['status', 'download_link']
            }
        ],
        'message' : 'API documentation'
    }
    return json_response(response)

#--> Get Config App
@app.route('/get_config', methods=['GET'])
def getConfig() -> Response:
    global config
    
    # Check if config is in cache
    cached_config = get_from_cache('config')
    if cached_config:
        return json_response(cached_config)
    
    try:
        x = TS()
        x.generateCookie()
        x.generateAuth()
        log = x.isLogin
        
        if log:
            config = {'status': 'success', **x.data}
        else:
            config = {
                'status': 'failed', 
                'message': 'cookie terabox nya invalid bos, coba lapor ke dapunta', 
                'mode': default_mode, 
                'cookie': ''
            }
    except Exception as e:
        config = {
            'status': 'failed', 
            'message': f'Error in config.json: {str(e)}', 
            'mode': default_mode, 
            'cookie': ''
        }
    
    # Cache the config for future requests
    set_in_cache('config', config, 600)  # 10 minutes cache
    
    return json_response(config)

#--> Get file
@app.route(rule='/generate_file', methods=['POST'])
@validate_request_data(['url'])
def getFile() -> Response:
    global config
    
    try:
        data: Dict[str, Any] = request.get_json()
        url = data.get('url')
        
        # Check cache first
        cache_key = f'file_{url}'
        cached_result = get_from_cache(cache_key)
        if cached_result:
            return json_response(cached_result)
        
        # Default result
        result = {'status': 'failed', 'message': 'invalid params'}
        
        # Get mode from config or use default
        mode = data.get('mode') or config.get('mode', default_mode)
        cookie = config.get('cookie', '')
        
        # Process based on mode
        if url and mode:
            if mode == 1:
                TF = TF1()
            elif mode == 2:
                TF = TF2(cookie)
            elif mode == 3:
                TF = TF3()
            else:
                return json_response({'status': 'failed', 'message': 'Invalid mode specified'})
                
            TF.search(url)
            result = TF.result
            
            # Cache successful results
            if result.get('status') == 'success':
                set_in_cache(cache_key, result)
                
    except Exception as e:
        result = {
            'status': 'failed', 
            'message': f'Error processing request: {str(e)}'
        }
        
    return json_response(result)

#--> Get link
@app.route(rule='/generate_link', methods=['POST'])
def getLink() -> Response:
    global config
    
    try:
        data: Dict[str, Any] = request.get_json()
        if not data:
            return json_response({'status': 'failed', 'message': 'Invalid JSON data in request'}, 400)
        
        # Get mode from request or config
        mode = data.get('mode') or config.get('mode', default_mode)
        
        # Check cache first
        cache_key = f"link_{mode}_{json.dumps(data, sort_keys=True)}"
        cached_result = get_from_cache(cache_key)
        if cached_result:
            return json_response(cached_result)
        
        # Default result
        result = {'status': 'failed', 'message': 'invalid params'}
        
        # Process based on mode
        if mode == 1:
            required_keys = {'fs_id', 'uk', 'shareid', 'timestamp', 'sign', 'js_token', 'cookie'}
            if all(key in data for key in required_keys):
                TL = TL1(**{key: data[key] for key in required_keys})
                TL.generate()
                result = TL.result
            else:
                missing_keys = [key for key in required_keys if key not in data]
                return json_response({
                    'status': 'failed', 
                    'message': f'Missing required parameters for mode 1: {missing_keys}'
                }, 400)
                
        elif mode == 2:
            if 'url' in data:
                TL = TL2(**{'url': data['url']})
                result = TL.result
            else:
                return json_response({
                    'status': 'failed', 
                    'message': 'Missing required parameter: url'
                }, 400)
                
        elif mode == 3:
            required_keys = {'shareid', 'uk', 'sign', 'timestamp', 'fs_id'}
            if all(key in data for key in required_keys):
                TL = TL3(**{key: data[key] for key in required_keys})
                TL.generate()
                result = TL.result
            else:
                missing_keys = [key for key in required_keys if key not in data]
                return json_response({
                    'status': 'failed', 
                    'message': f'Missing required parameters for mode 3: {missing_keys}'
                }, 400)
                
        else:
            return json_response({
                'status': 'failed', 
                'message': f'Invalid mode: {mode}'
            }, 400)
        
        # Cache successful results
        if result.get('status') == 'success':
            set_in_cache(cache_key, result)
            
    except Exception as e:
        result = {
            'status': 'failed', 
            'message': f'Error processing request: {str(e)}'
        }
        
    return json_response(result)

#--> Error handling
@app.errorhandler(404)
def not_found(error):
    return json_response({
        'status': 'failed',
        'message': 'Endpoint not found'
    }, 404)

@app.errorhandler(500)
def server_error(error):
    return json_response({
        'status': 'failed',
        'message': 'Internal server error'
    }, 500)

@app.errorhandler(405)
def method_not_allowed(error):
    return json_response({
        'status': 'failed',
        'message': 'Method not allowed'
    }, 405)

#--> Initialization
if __name__ == '__main__':
    # Clean cache periodically
    @app.before_request
    def clean_expired_cache():
        current_time = time.time()
        expired_keys = [k for k, v in cache_expiry.items() if current_time > v]
        for k in expired_keys:
            if k in cache:
                del cache[k]
            del cache_expiry[k]
    
    app.run(debug=True, threaded=True)

# Example URLs:
# https://1024terabox.com/s/1eBHBOzcEI-VpUGA_xIcGQg
# https://dm.terabox.com/indonesian/sharing/link?surl=KKG3LQ7jaT733og97CBcGg