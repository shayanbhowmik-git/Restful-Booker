from api.auth_client import create_token
from tests.conftest import read_json,base_url


data = read_json("testdata/post_request_body.json")

def test_negative_create_booking(request_context):
    response = request_context.post(f"{base_url}/booking/negative", data=data)
    assert response.status == 404
    assert response.status_text == "Not Found"


def test_nagative_get_all_booking(request_context):
    response = request_context.get(f"{base_url}/booking/nagative")
    assert response.status == 404
    assert response.status_text == "Not Found"