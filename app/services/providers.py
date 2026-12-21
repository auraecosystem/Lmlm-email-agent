import httpx

class GmailProvider:
    def __init__(self, access_token: str):
        self.headers = {"Authorization": f"Bearer {access_token}"}

    async def list_message_ids(self, page_token: str | None = None):
        params = {"maxResults": 100}
        if page_token:
            params["pageToken"] = page_token
        async with httpx.AsyncClient(timeout=30) as client:
            response = await client.get("https://gmail.googleapis.com/gmail/v1/users/me/messages", headers=self.headers, params=params)
            response.raise_for_status()
            return response.json()

class OutlookProvider:
    def __init__(self, access_token: str):
        self.headers = {"Authorization": f"Bearer {access_token}", "Prefer": 'outlook.body-content-type="text"'}

    async def list_messages(self, next_link: str | None = None):
        url = next_link or "https://graph.microsoft.com/v1.0/me/messages?$top=50&$select=id,conversationId,from,subject,body,receivedDateTime,isRead"
        async with httpx.AsyncClient(timeout=30) as client:
            response = await client.get(url, headers=self.headers)
            response.raise_for_status()
            return response.json()
