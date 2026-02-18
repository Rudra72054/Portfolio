import requests

def test_chat():
    url = "http://127.0.0.1:5000/chat"
    payload = {
        "message": "What is Rudra's key skill?"
    }

    try:
        response = requests.post(url, json=payload, timeout=5)

        # Check HTTP status
        response.raise_for_status()

        # Try parsing JSON safely
        try:
            data = response.json()
        except ValueError:
            print("Server did not return valid JSON.")
            print("Raw Response:", response.text)
            return

        print("Chatbot verification successful!")
        print("Response:", data.get("response", "No 'response' field found."))

    except requests.exceptions.ConnectionError:
        print("Error: Could not connect to the server. Is Flask running on port 5000?")
    except requests.exceptions.Timeout:
        print("Error: Request timed out.")
    except requests.exceptions.HTTPError as err:
        print(f"HTTP Error: {err}")
        print("Response:", response.text)
    except Exception as e:
        print(f"Unexpected error: {str(e)}")


if __name__ == "__main__":
    test_chat()
