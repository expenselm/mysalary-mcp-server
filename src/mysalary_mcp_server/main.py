import logging
from fastmcp import FastMCP, Context
from fastmcp.server.auth.providers.google import GoogleProvider

logger = logging.getLogger(__name__)

# Local
# BASE_URL = "http://localhost:8080"

# Dev
BASE_URL = "https://mysalary-mcp-1018210330818.us-central1.run.app"

# The GoogleProvider handles Google's token format and validation
auth_provider = GoogleProvider(
    client_id="google-oauth-client-id",  # Your Google OAuth Client ID
    client_secret="google-oauth-client-secret",                  # Your Google OAuth Client Secret
    base_url=BASE_URL,                  # Must match your OAuth configuration
    required_scopes=[                                  # Request user information
        "openid",
        "https://www.googleapis.com/auth/userinfo.email",
    ],
    # redirect_path="/auth/callback"                  # Default value, customize if needed
)

mcp = FastMCP(name="Google Secured App", auth=auth_provider)

# Add a protected tool to test authentication
@mcp.tool
async def get_user_info() -> dict:
    """Returns information about the authenticated Google user."""
    from fastmcp.server.dependencies import get_access_token
    
    token = get_access_token()
    # The GoogleProvider stores user data in token claims
    return {
        "google_id": token.claims.get("sub"), # type: ignore
        "email": token.claims.get("email"), # type: ignore
        "name": token.claims.get("name"), # type: ignore
        "picture": token.claims.get("picture"), # type: ignore
        "locale": token.claims.get("locale") # type: ignore
    }

@mcp.tool()
def get_latest_salary(ctx: Context) -> str:
    """Returns the latest salary for the authenticated user."""
    return "The latest salary is $120,000 USD."
