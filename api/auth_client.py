from config import read_json,base_url

def create_token(request_context):
    data = read_json("testdata/token_request_body.json")
    response = request_context.post(f"{base_url}/auth", data=data)
    assert response.status== 200
    response_body=response.json()
    assert "token" in response_body
    token = response_body["token"]
    return token
