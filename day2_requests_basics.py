"""
Day 2 - Step 1: Python `requests` Library Basics
=================================================
AI Engineer 30-Day Plan | Sairohith Jillepalli

📌 RUN THIS ON YOUR LOCAL MACHINE with your venv activated:
   cd ai-engineer-30days
   source venv/bin/activate      (Mac/Linux) or venv\\Scripts\\activate (Windows)
   pip install requests
   python day2_requests_basics.py

WHAT IS THE `requests` LIBRARY?
--------------------------------
- Python's most popular HTTP library (over 300M downloads/month)
- Makes HTTP calls simple and human-readable
- Built on top of urllib3 (Python's lower-level HTTP library)

WHY `requests` OVER Python's built-in `urllib`?
- urllib is verbose and complex (like using raw HttpURLConnection in Java)
- requests is clean and intuitive (like using RestTemplate/WebClient in Spring)

Java vs Python comparison:
    Java (RestTemplate):
        RestTemplate restTemplate = new RestTemplate();
        ResponseEntity<String> response = restTemplate.getForEntity(url, String.class);
    
    Python (requests):
        response = requests.get(url)

That's it. One line. Let's learn everything about it.
"""

import requests
import json

# ==========================================================================
# PRACTICE API - Free, no auth needed, perfect for learning
# ==========================================================================
# jsonplaceholder.typicode.com is a free fake REST API
# It supports GET, POST, PUT, PATCH, DELETE
# POST/PUT/PATCH/DELETE won't actually save data, but returns valid responses
BASE_URL = "https://jsonplaceholder.typicode.com"


# ============================================================================
# PART A: INSTALLATION & SETUP
# ============================================================================
"""
Installation:
    pip install requests

That's all you need. No extra configuration, no XML files, no annotations.

In Java (Spring Boot), you'd need:
    - spring-boot-starter-web dependency
    - RestTemplate or WebClient bean configuration
    - Possibly Jackson for JSON parsing

In Python:
    - pip install requests
    - import requests
    - Done.
"""


# ============================================================================
# PART B: HTTP METHODS
# ============================================================================

def demonstrate_get():
    """
    GET Request - Fetching Data
    ---------------------------
    Most common HTTP method. Used to retrieve data from a server.
    
    Java equivalent (Spring):
        ResponseEntity<String> response = restTemplate.getForEntity(
            "https://jsonplaceholder.typicode.com/posts/1", String.class);
    """
    print("=" * 60)
    print("1. SIMPLE GET REQUEST")
    print("=" * 60)
    
    # Basic GET - fetches a single post
    response = requests.get(f"{BASE_URL}/posts/1", timeout=10)
    
    # What you get back is a Response object with many useful attributes
    print(f"Status Code: {response.status_code}")              # 200
    print(f"Content Type: {response.headers['Content-Type']}") # application/json
    print(f"Response JSON: {response.json()}")                  # Parsed dict
    print()
    
    # ---- GET with Query Parameters ----
    print("=" * 60)
    print("2. GET WITH QUERY PARAMETERS")
    print("=" * 60)
    """
    Instead of manually building URLs like:
        "https://api.example.com/posts?userId=1&limit=5"
    
    Use the `params` argument - requests builds the URL for you.
    This is similar to UriComponentsBuilder in Spring.
    """
    
    params = {
        "userId": 1,        # Filter posts by user ID
        "_limit": 3          # Limit to 3 results
    }
    response = requests.get(
        f"{BASE_URL}/posts",
        params=params,
        timeout=10
    )
    
    # requests automatically encodes the URL:
    # https://jsonplaceholder.typicode.com/posts?userId=1&_limit=3
    print(f"Request URL: {response.url}")  # See the full URL with params
    print(f"Number of posts: {len(response.json())}")
    for post in response.json():
        print(f"  - Post {post['id']}: {post['title'][:50]}...")
    print()


def demonstrate_post():
    """
    POST Request - Sending/Creating Data
    -------------------------------------
    Used to send data to a server to create a resource.
    
    Java equivalent (Spring):
        HttpEntity<Map<String, Object>> request = new HttpEntity<>(body, headers);
        ResponseEntity<String> response = restTemplate.postForEntity(url, request, String.class);
    """
    print("=" * 60)
    print("3. POST REQUEST - Sending JSON Data")
    print("=" * 60)
    
    # The data we want to send (like a Java Map or DTO)
    new_post = {
        "title": "Learning Python Requests",
        "body": "This is my Day 2 of the AI Engineer plan",
        "userId": 1
    }
    
    # POST with JSON body
    # `json=` automatically:
    #   1. Serializes the dict to JSON string
    #   2. Sets Content-Type header to application/json
    response = requests.post(
        f"{BASE_URL}/posts",
        json=new_post,      # Use json= for JSON data (most common for APIs)
        timeout=10
    )
    
    print(f"Status Code: {response.status_code}")  # 201 Created
    print(f"Created Post: {response.json()}")
    print()
    
    # ---- POST with Form Data ----
    print("=" * 60)
    print("4. POST REQUEST - Sending Form Data")
    print("=" * 60)
    """
    Sometimes APIs expect form-encoded data instead of JSON.
    Use `data=` instead of `json=`
    
    This is like submitting an HTML form.
    Content-Type becomes: application/x-www-form-urlencoded
    """
    
    form_data = {
        "username": "sairohith",
        "password": "test123"
    }
    
    # Using data= for form-encoded data
    response = requests.post(
        f"{BASE_URL}/posts",
        data=form_data,     # Use data= for form data
        timeout=10
    )
    
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.json()}")
    print()


def demonstrate_put_patch_delete():
    """
    PUT, PATCH, DELETE - Updating and Removing Data
    ------------------------------------------------
    PUT    = Full update (replace entire resource)
    PATCH  = Partial update (update specific fields)
    DELETE = Remove a resource
    
    Java equivalents:
        restTemplate.put(url, request);
        restTemplate.patchForObject(url, request, String.class);
        restTemplate.delete(url);
    """
    print("=" * 60)
    print("5. PUT REQUEST - Full Update")
    print("=" * 60)
    
    # PUT replaces the entire resource
    updated_post = {
        "id": 1,
        "title": "Updated Title",
        "body": "Completely new body content",
        "userId": 1
    }
    
    response = requests.put(
        f"{BASE_URL}/posts/1",
        json=updated_post,
        timeout=10
    )
    print(f"PUT Status: {response.status_code}")
    print(f"Updated: {response.json()}")
    print()
    
    # ---- PATCH - Partial Update ----
    print("=" * 60)
    print("6. PATCH REQUEST - Partial Update")
    print("=" * 60)
    
    # PATCH only sends the fields you want to change
    partial_update = {
        "title": "Only updating the title"
    }
    
    response = requests.patch(
        f"{BASE_URL}/posts/1",
        json=partial_update,
        timeout=10
    )
    print(f"PATCH Status: {response.status_code}")
    print(f"Patched: {response.json()}")
    print()
    
    # ---- DELETE ----
    print("=" * 60)
    print("7. DELETE REQUEST")
    print("=" * 60)
    
    response = requests.delete(f"{BASE_URL}/posts/1", timeout=10)
    print(f"DELETE Status: {response.status_code}")  # 200 = success
    print()


# ============================================================================
# PART C: REQUEST COMPONENTS (Headers, Auth, Params)
# ============================================================================

def demonstrate_headers():
    """
    HTTP Headers
    ------------
    Headers carry metadata about the request/response.
    
    Common headers you'll use with AI APIs:
    - Authorization: API key or Bearer token
    - Content-Type: What format the body is in
    - Accept: What format you want back
    - x-api-key: Custom header (used by Anthropic/Claude API)
    
    Java equivalent:
        HttpHeaders headers = new HttpHeaders();
        headers.set("Authorization", "Bearer token");
        headers.setContentType(MediaType.APPLICATION_JSON);
    """
    print("=" * 60)
    print("8. CUSTOM HEADERS")
    print("=" * 60)
    
    # Setting custom headers
    headers = {
        "Content-Type": "application/json",      # Body format
        "Accept": "application/json",             # Expected response format
        "Authorization": "Bearer fake-token-123", # Auth token
        "x-api-key": "fake-api-key",              # Custom header (Claude uses this)
        "User-Agent": "AI-Engineer-Day2/1.0"      # Identify your app
    }
    
    response = requests.get(
        f"{BASE_URL}/posts/1",
        headers=headers,
        timeout=10
    )
    
    print(f"Status: {response.status_code}")
    
    # Reading RESPONSE headers
    print(f"\nResponse Headers:")
    for key, value in response.headers.items():
        print(f"  {key}: {value}")
    print()


def demonstrate_auth_patterns():
    """
    Authentication Patterns
    -----------------------
    Different APIs use different auth methods. Here are the most common:
    
    1. API Key in Header (Claude, OpenAI)
    2. Bearer Token (OAuth, JWT)
    3. Basic Auth (username/password)
    4. API Key in Query Param (some older APIs)
    """
    print("=" * 60)
    print("9. AUTHENTICATION PATTERNS (Reference)")
    print("=" * 60)
    
    # Pattern 1: API Key in Custom Header (Claude API style)
    # This is what you'll use most in AI engineering
    print("""
    Pattern 1 - Claude API (x-api-key header):
    headers = {
        "x-api-key": os.getenv("ANTHROPIC_API_KEY"),
        "anthropic-version": "2023-06-01",
        "Content-Type": "application/json"
    }
    response = requests.post(url, headers=headers, json=body)
    """)
    
    # Pattern 2: Bearer Token (OpenAI style)
    print("""    Pattern 2 - OpenAI API (Bearer token):
    headers = {
        "Authorization": f"Bearer {os.getenv('OPENAI_API_KEY')}",
        "Content-Type": "application/json"
    }
    response = requests.post(url, headers=headers, json=body)
    """)
    
    # Pattern 3: Basic Auth (username:password)
    print("""    Pattern 3 - Basic Auth:
    response = requests.get(url, auth=("username", "password"))
    # requests auto-encodes to Base64
    """)
    
    # Pattern 4: API Key in Query Params (less secure)
    print("""    Pattern 4 - API Key in Query Params (avoid if possible):
    response = requests.get(url, params={"api_key": "your-key"})
    # Key visible in URL - less secure!
    """)


# ============================================================================
# PART D: RESPONSE HANDLING
# ============================================================================

def demonstrate_response_handling():
    """
    Response Object - Everything you can do with it
    ------------------------------------------------
    The Response object has many useful attributes and methods.
    
    Java equivalent:
        ResponseEntity gives you getStatusCode(), getBody(), getHeaders()
        But Python's Response object is much richer.
    """
    print("=" * 60)
    print("10. RESPONSE OBJECT - All Attributes")
    print("=" * 60)
    
    response = requests.get(f"{BASE_URL}/posts/1", timeout=10)
    
    # --- Status Code ---
    print(f"Status Code: {response.status_code}")         # 200
    print(f"Status OK?: {response.ok}")                    # True (200-299)
    print(f"Reason: {response.reason}")                    # "OK"
    print()
    
    # --- Response Body - 3 ways to read it ---
    
    # Method 1: .json() - Parse as JSON → returns Python dict
    # MOST COMMON for API responses
    data = response.json()
    print(f"JSON (dict): {type(data)} → {data['title'][:40]}...")
    
    # Method 2: .text - Raw text string
    text = response.text
    print(f"Text (str):  {type(text)} → {text[:60]}...")
    
    # Method 3: .content - Raw bytes (for binary data like images, files)
    raw = response.content
    print(f"Bytes:       {type(raw)} → {len(raw)} bytes")
    print()
    
    # --- Response Headers ---
    print("Response Headers (selected):")
    print(f"  Content-Type: {response.headers.get('Content-Type')}")
    print(f"  Cache-Control: {response.headers.get('Cache-Control', 'Not set')}")
    print()
    
    # --- Timing & Metadata ---
    print(f"Response Time: {response.elapsed.total_seconds():.3f} seconds")
    print(f"Encoding: {response.encoding}")
    print(f"URL: {response.url}")
    print()


def demonstrate_status_codes():
    """
    HTTP Status Codes - Quick Reference
    ------------------------------------
    You know these from Spring Boot, but here's Python handling.
    
    1xx: Informational
    2xx: Success       → 200 OK, 201 Created, 204 No Content
    3xx: Redirection   → 301 Moved, 302 Found
    4xx: Client Error  → 400 Bad Request, 401 Unauthorized, 403 Forbidden, 404 Not Found
    5xx: Server Error  → 500 Internal Error, 502 Bad Gateway, 503 Unavailable
    """
    print("=" * 60)
    print("11. STATUS CODE HANDLING")
    print("=" * 60)
    
    response = requests.get(f"{BASE_URL}/posts/1", timeout=10)
    
    # Method 1: Check status code directly
    if response.status_code == 200:
        print("✅ Success! Got the data.")
    elif response.status_code == 404:
        print("❌ Not found.")
    elif response.status_code == 401:
        print("🔒 Unauthorized - check your API key.")
    
    # Method 2: Use .ok property (True for any 200-299 status)
    if response.ok:
        print("✅ Response is OK (status 200-299)")
    
    # Method 3: raise_for_status() - BEST PRACTICE
    # Does nothing for 2xx, raises HTTPError for 4xx/5xx
    try:
        response.raise_for_status()
        print("✅ No error raised - status is good")
    except requests.exceptions.HTTPError as e:
        print(f"❌ HTTP Error: {e}")
    print()


# ============================================================================
# PART E: ERROR HANDLING & BEST PRACTICES
# ============================================================================

def demonstrate_error_handling():
    """
    Error Handling - Production-Ready Patterns
    -------------------------------------------
    Things can go wrong: network issues, timeouts, bad responses.
    Always handle errors gracefully.
    
    Java equivalent:
        try { restTemplate.getForEntity(...); }
        catch (HttpClientErrorException e) { ... }
        catch (ResourceAccessException e) { ... }
    """
    print("=" * 60)
    print("12. ERROR HANDLING - Production Pattern")
    print("=" * 60)
    
    # ---- COMPREHENSIVE ERROR HANDLING ----
    # This is the pattern you should use in ALL production code
    
    url = f"{BASE_URL}/posts/1"
    
    try:
        # Step 1: Make request with timeout
        response = requests.get(url, timeout=10)
        
        # Step 2: Check for HTTP errors (4xx, 5xx)
        response.raise_for_status()
        
        # Step 3: Parse and use the data
        data = response.json()
        print(f"✅ Success: {data['title'][:40]}...")
        
    except requests.exceptions.Timeout:
        # Server took too long to respond
        print("⏰ Request timed out. Server is slow or down.")
        
    except requests.exceptions.ConnectionError:
        # Can't reach the server at all (no internet, bad URL, DNS failure)
        print("🔌 Connection error. Check your internet or the URL.")
        
    except requests.exceptions.HTTPError as e:
        # Server returned an error status (4xx, 5xx)
        print(f"❌ HTTP Error: {e}")
        print(f"   Status Code: {e.response.status_code}")
        print(f"   Response Body: {e.response.text[:100]}")
        
    except requests.exceptions.JSONDecodeError:
        # Response body isn't valid JSON
        print("📄 Response is not valid JSON")
        print(f"   Raw text: {response.text[:100]}")
        
    except requests.exceptions.RequestException as e:
        # Catch-all for any other requests error
        print(f"💥 Request failed: {e}")
    
    print()

    # ---- Exception Hierarchy ----
    print("Exception Hierarchy (most specific → least specific):")
    print("""
    requests.exceptions.RequestException      ← Catch-all (base class)
    ├── ConnectionError                       ← Can't reach server
    │   └── ProxyError                        ← Proxy issue
    ├── HTTPError                             ← 4xx/5xx responses
    ├── URLRequired                           ← No URL provided
    ├── TooManyRedirects                      ← Too many 3xx redirects
    ├── Timeout                               ← Request took too long
    │   ├── ConnectTimeout                    ← Couldn't connect in time
    │   └── ReadTimeout                       ← Connected but response too slow
    └── JSONDecodeError                       ← Response isn't valid JSON
    """)


def demonstrate_timeouts():
    """
    Timeouts - ALWAYS Set Them!
    ---------------------------
    Without a timeout, your code can hang FOREVER waiting for a response.
    This is one of the most common bugs in production systems.
    
    In Spring Boot, you'd configure:
        restTemplate.setRequestFactory(new SimpleClientHttpRequestFactory());
        factory.setConnectTimeout(5000);
        factory.setReadTimeout(10000);
    
    In Python, it's just one parameter.
    """
    print("=" * 60)
    print("13. TIMEOUTS")
    print("=" * 60)
    
    # Option 1: Single timeout (applies to both connect + read)
    response = requests.get(f"{BASE_URL}/posts/1", timeout=10)
    print(f"Single timeout (10s): Status {response.status_code}")
    
    # Option 2: Tuple timeout (connect_timeout, read_timeout)
    response = requests.get(
        f"{BASE_URL}/posts/1",
        timeout=(3, 10)  # 3 seconds to connect, 10 seconds to read
    )
    print(f"Tuple timeout (3s connect, 10s read): Status {response.status_code}")
    
    print("""
    💡 Recommended Timeouts by API Type:
    ┌──────────────────────────┬──────────────────────┐
    │ API Type                 │ Timeout              │
    ├──────────────────────────┼──────────────────────┤
    │ Regular REST APIs        │ timeout=(3, 10)      │
    │ Claude / Anthropic API   │ timeout=(5, 120)     │
    │ OpenAI API               │ timeout=(5, 120)     │
    │ Gemini API               │ timeout=(5, 60)      │
    │ File uploads             │ timeout=(5, 300)     │
    └──────────────────────────┴──────────────────────┘
    
    LLMs can take 30-60+ seconds for long responses!
    """)


def demonstrate_sessions():
    """
    Sessions - Reusing Connections
    ------------------------------
    A Session object persists settings across requests.
    Perfect when making multiple calls to the same API.
    
    Benefits:
    1. Reuses TCP connections (faster!)
    2. Persists headers, cookies, auth across requests
    3. Cleaner code - set headers once
    
    Java equivalent:
        Like configuring a single RestTemplate bean with default headers
        and using it across your @Service class.
    """
    print("=" * 60)
    print("14. SESSIONS - Reusing Connections")
    print("=" * 60)
    
    # WITHOUT sessions (repetitive, slow):
    # headers = {"Accept": "application/json", "Authorization": "Bearer token"}
    # r1 = requests.get(url1, headers=headers, timeout=10)  # New TCP connection
    # r2 = requests.get(url2, headers=headers, timeout=10)  # Another new connection
    # r3 = requests.get(url3, headers=headers, timeout=10)  # Yet another connection
    
    # WITH sessions (clean, fast, reuses connections):
    session = requests.Session()
    
    # Set default headers ONCE - they apply to ALL requests from this session
    session.headers.update({
        "Accept": "application/json",
        "User-Agent": "AI-Engineer-Day2/1.0"
    })
    
    # All requests now reuse the TCP connection and headers
    r1 = session.get(f"{BASE_URL}/posts/1", timeout=10)
    r2 = session.get(f"{BASE_URL}/posts/2", timeout=10)
    r3 = session.get(f"{BASE_URL}/posts/3", timeout=10)
    
    print(f"Post 1: {r1.json()['title'][:40]}...")
    print(f"Post 2: {r2.json()['title'][:40]}...")
    print(f"Post 3: {r3.json()['title'][:40]}...")
    print()
    
    # You can also use sessions as context managers (auto-cleanup)
    with requests.Session() as s:
        s.headers.update({"Accept": "application/json"})
        resp = s.get(f"{BASE_URL}/posts/4", timeout=10)
        print(f"Post 4 (context manager): {resp.json()['title'][:40]}...")
    
    print()
    
    # ---- SESSION PATTERN FOR AI APIs ----
    print("🔑 Session Pattern for AI APIs:")
    print("""
    import os
    
    # Create a reusable session for Claude API
    claude_session = requests.Session()
    claude_session.headers.update({
        "x-api-key": os.getenv("ANTHROPIC_API_KEY"),
        "anthropic-version": "2023-06-01",
        "Content-Type": "application/json"
    })
    
    # Now every call automatically has your API key and headers
    response = claude_session.post(
        "https://api.anthropic.com/v1/messages",
        json={"model": "claude-sonnet-4-6", "max_tokens": 1024, "messages": [...]},
        timeout=(5, 120)
    )
    """)


def demonstrate_json_deep_dive():
    """
    Working with JSON - Deep Dive
    ------------------------------
    Since 90%+ of API responses are JSON, let's master this.
    
    Python dict ↔ JSON string conversion:
    - json.dumps(dict)  → Python dict to JSON string (serialization)
    - json.loads(str)   → JSON string to Python dict (deserialization)
    - response.json()   → Shortcut for json.loads(response.text)
    """
    print("=" * 60)
    print("15. JSON HANDLING - Deep Dive")
    print("=" * 60)
    
    # Fetch a post
    response = requests.get(f"{BASE_URL}/posts/1", timeout=10)
    data = response.json()  # Auto-parses JSON → dict
    
    # Accessing nested data (like working with a Java Map)
    print(f"Title: {data['title']}")
    print(f"User ID: {data['userId']}")
    print()
    
    # --- json.dumps() - Dict to formatted JSON string ---
    print("Pretty-printed JSON:")
    print(json.dumps(data, indent=2))
    print()
    
    # --- Building a request body ---
    request_body = {
        "model": "claude-sonnet-4-6",
        "max_tokens": 1024,
        "messages": [
            {
                "role": "user",
                "content": "Hello, Claude!"
            }
        ]
    }
    
    # When you use json= in requests.post(), it does this automatically:
    # 1. json.dumps(request_body)  → converts dict to JSON string
    # 2. Sets Content-Type: application/json header
    print("Request body that would be sent to Claude API:")
    print(json.dumps(request_body, indent=2))
    print()
    
    # --- Handling missing keys safely ---
    print("Safe key access:")
    print(f"  .get() with default: {data.get('missing_key', 'Not found')}")
    print(f"  .get() without default: {data.get('missing_key')}")  # Returns None
    
    # For nested dicts, chain .get() calls
    nested = {"response": {"choices": [{"text": "Hello"}]}}
    text = nested.get("response", {}).get("choices", [{}])[0].get("text", "")
    print(f"  Nested access: {text}")
    print()


def demonstrate_best_practices():
    """
    Summary: Best Practices for Production Code
    """
    print("=" * 60)
    print("16. BEST PRACTICES SUMMARY")
    print("=" * 60)
    
    print("""
    ✅ DO:
    1. ALWAYS set timeouts          → requests.get(url, timeout=10)
    2. ALWAYS use raise_for_status() → response.raise_for_status()
    3. Use try/except blocks        → Handle network errors gracefully
    4. Use sessions for repeated calls → Reuses connections, cleaner code
    5. Use json= for JSON bodies    → Auto-serializes + sets Content-Type
    6. Use params= for query strings → Auto-encodes special characters
    7. Store API keys in env vars   → os.getenv("API_KEY") or python-dotenv
    8. Log response times           → response.elapsed.total_seconds()
    
    ❌ DON'T:
    1. Don't skip timeouts          → Your code could hang forever
    2. Don't hardcode API keys      → Use os.getenv() or python-dotenv
    3. Don't ignore status codes    → Always check .ok or raise_for_status()
    4. Don't build URLs manually    → Use params= parameter
    5. Don't use urllib directly     → requests is better in every way
    6. Don't use data= for JSON     → Use json= (data= is for form data)
    
    🔑 PRODUCTION TEMPLATE:
    
    import requests
    import os
    
    session = requests.Session()
    session.headers.update({
        "Authorization": f"Bearer {os.getenv('API_KEY')}",
        "Content-Type": "application/json"
    })
    
    try:
        response = session.post(url, json=body, timeout=(5, 30))
        response.raise_for_status()
        data = response.json()
        # Use data...
    except requests.exceptions.HTTPError as e:
        print(f"API error {e.response.status_code}: {e.response.text}")
    except requests.exceptions.RequestException as e:
        print(f"Request failed: {e}")
    """)


# ============================================================================
# MAIN EXECUTION
# ============================================================================

if __name__ == "__main__":
    print("\n🚀 Day 2 - Step 1: Python Requests Library Basics\n")
    print("Using practice API: jsonplaceholder.typicode.com\n")
    
    # Part B: HTTP Methods
    demonstrate_get()
    demonstrate_post()
    demonstrate_put_patch_delete()
    
    # Part C: Headers & Auth
    demonstrate_headers()
    demonstrate_auth_patterns()
    
    # Part D: Response Handling
    demonstrate_response_handling()
    demonstrate_status_codes()
    
    # Part E: Error Handling & Best Practices
    demonstrate_error_handling()
    demonstrate_timeouts()
    demonstrate_sessions()
    demonstrate_json_deep_dive()
    demonstrate_best_practices()
    
    print("=" * 60)
    print("✅ Step 1 Complete! You now know Python requests inside-out.")
    print("Next up: Step 2 - Calling a Public API (real-world practice)")
    print("=" * 60)