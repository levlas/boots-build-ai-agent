import importlib
import pkgutil
from google.genai import types
import functions

def load_tools():
    schemas = []
    func_map = {}
    
    # Iterate over all modules in the 'functions' package
    for _, name, _ in pkgutil.iter_modules(functions.__path__):
        try:
            module = importlib.import_module(f"functions.{name}")
            
            # Find the schema object (convention: starts with 'schema_')
            schema = next((getattr(module, attr) for attr in dir(module) if attr.startswith("schema_")), None)
            
            if schema:
                schemas.append(schema)
                # The implementation function should have the same name as the schema's name
                func_name = schema.name
                func = getattr(module, func_name, None)
                if func:
                    func_map[func_name] = func
        except Exception as e:
            print(f"Error loading module functions.{name}: {e}")
                
    return schemas, func_map

_schemas, _function_map = load_tools()

available_functions = types.Tool(
    function_declarations=_schemas,
)

def call_function(function_call, verbose=False):
    if verbose:
        print(f"Calling function: {function_call.name}({function_call.args})")
    else:
        print(f" - Calling function: {function_call.name}")
    
    function_name = function_call.name or ""
    
    if function_name not in _function_map:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"},
                )
            ],
        )
    else:
        # Convert args to dict
        args = dict(function_call.args) if function_call.args else {}
        
        args["working_directory"] = "./calculator"
        
        try:
            function_result = _function_map[function_name](**args)
        except Exception as e:
             function_result = f"Error executing {function_name}: {e}"
        
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"result": function_result},
                )
            ],
        )
