import openviking as ov

class OpenVK:
    
    @staticmethod
    def get_client(cls):

        # Get Backend Url from env OPENVK_BACKEND
        backend_url = os.getenv("OPENVK_BACKEND")

        # Get API key from env OPENVK_API_KEY
        api_key = os.getenv("OPENVK_API_KEY")


        # Connect to remote services
        client = ov.OpenViking(url=backend_url, api_key=api_key)
        client.initialize()

        return client

