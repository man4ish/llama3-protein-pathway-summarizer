import subprocess
import json

def run_llama3(prompt: str) -> str:
    """
    Run the Llama 3 model locally using Ollama and return its response.
    """
    try:
        # Run the Ollama command
        result = subprocess.run(
            ["ollama", "run", "llama3:latest"],
            input=prompt,
            text=True,
            capture_output=True,
            timeout=120
        )

        # Handle errors
        if result.returncode != 0:
            raise RuntimeError(f"Ollama failed: {result.stderr.strip()}")

        # Parse and clean up response
        response = result.stdout.strip()
        if not response:
            raise RuntimeError("No response received from Llama 3.")

        return response

    except subprocess.TimeoutExpired:
        raise RuntimeError("Llama 3 request timed out.")
    except Exception as e:
        raise RuntimeError(f"Error running Llama 3: {str(e)}")

