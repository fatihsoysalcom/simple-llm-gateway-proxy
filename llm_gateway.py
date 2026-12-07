import http.server
import socketserver
import json
import os
import requests

# Configuration
PORT = 8000
# Replace with your actual LLM API endpoint and API key
# For demonstration, we'll use a placeholder. In a real scenario, 
# you'd configure this to point to OpenAI, Anthropic, or your own LLM.
LLM_API_URL = os.environ.get("LLM_API_URL", "https://api.example.com/v1/chat/completions")
LLM_API_KEY = os.environ.get("LLM_API_KEY", "YOUR_API_KEY")

class LLMGatewayHandler(http.server.SimpleHTTPRequestHandler):
    def do_POST(self):
        content_length = int(self.headers['Content-Length'])
        post_data = self.rfile.read(content_length)
        request_data = json.loads(post_data)

        # --- LLM Gateway Logic Start ---
        # This is where you'd implement routing, model selection, 
        # prompt engineering, caching, rate limiting, etc.
        # For this simple example, we just forward the request.

        # Prepare the request to the actual LLM API
        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {LLM_API_KEY}"
        }
        # In a real gateway, you might modify 'request_data' here
        # based on the incoming request or routing rules.
        # For example, selecting a different model:
        # if "model_override" in request_data:
        #     request_data["model"] = request_data.pop("model_override")

        try:
            # Forward the request to the LLM API
            response = requests.post(LLM_API_URL, headers=headers, json=request_data)
            response.raise_for_status() # Raise an exception for bad status codes

            # Process the LLM response (optional)
            llm_response_data = response.json()
            # You might add logging, transform the response, etc. here.

            # Send response back to the client
            self.send_response(200)
            self.send_header("Content-type", "application/json")
            self.end_headers()
            self.wfile.write(json.dumps(llm_response_data).encode('utf-8'))

        except requests.exceptions.RequestException as e:
            self.send_error(500, f"LLM API Error: {e}")
        except json.JSONDecodeError:
            self.send_error(400, "Invalid JSON received from LLM API")
        except Exception as e:
            self.send_error(500, f"An unexpected error occurred: {e}")
        # --- LLM Gateway Logic End ---


if __name__ == "__main__":
    # Ensure LLM_API_URL and LLM_API_KEY are set for a real test
    if LLM_API_URL == "https://api.example.com/v1/chat/completions" or LLM_API_KEY == "YOUR_API_KEY":
        print("\nWARNING: Using placeholder LLM API URL and API Key. This example will not connect to a real LLM.")
        print("Please set LLM_API_URL and LLM_API_KEY environment variables for a real test.")
        print("Example: export LLM_API_URL='http://localhost:11434/v1/chat/completions' && export LLM_API_KEY='ollama' (if using Ollama)")
        print("\nStarting dummy gateway on port {PORT}...")
    else:
        print(f"Starting LLM Gateway on port {PORT}...")
        print(f"Forwarding requests to: {LLM_API_URL}")

    with socketserver.TCPServer(("", PORT), LLMGatewayHandler) as httpd:
        httpd.serve_forever()
