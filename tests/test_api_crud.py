import pytest

from api.auth_client import create_token
from config import read_json,base_url


data = read_json("testdata/post_request_body.json")
@pytest.mark.regression
@pytest.mark.sanity
def test_create_booking(request_context):
    response = request_context.post(f"{base_url}/booking", data=data)
    assert response.status == 200
    response_body=response.json()
    print("\nCreate Booking Response:", response_body)
    assert "bookingid" in response_body
    assert "booking" in response_body
    booking = response_body["booking"]
    assert booking["firstname"] == data["firstname"]
    assert booking["lastname"] == data["lastname"]
    assert booking["totalprice"] == data["totalprice"]
    assert booking["depositpaid"] == data["depositpaid"]
    assert booking["bookingdates"]["checkin"] == data["bookingdates"]["checkin"]
    assert booking["bookingdates"]["checkout"] == data["bookingdates"]["checkout"]
    global bookingid
    bookingid = response_body["bookingid"]
@pytest.mark.regression
@pytest.mark.sanity
def test_booking_by_id(request_context):
    response = request_context.get(f"{base_url}/booking/{bookingid}")
    assert response.status == 200
    response_body=response.json()
    assert "firstname" in response_body
    assert "lastname" in response_body
@pytest.mark.regression
@pytest.mark.sanity
def test_get_booking_by_name(request_context):
    name_params= {"firstname": f"{data['firstname']}", "lastname": f"{data['lastname']}"}
    response = request_context.get(f"{base_url}/booking",params=name_params)
    assert response.ok
    assert response.status==200
    response_body=response.json()
    for item in response_body:
        assert 'bookingid' in item
@pytest.mark.regression
def test_get_booking_by_dates(request_context):
    dates_para={"checkin": f"{data['bookingdates']['checkin']}", "checkout": f"{data['bookingdates']['checkout']}"}
    response = request_context.get(f"{base_url}/booking/", params=dates_para)
    assert response.ok
    assert response.status==200
    response_body=response.json()
    for item in response_body:
        assert 'bookingid' in item
@pytest.mark.regression
def test_partial_update_booking(request_context):
    partial_update_data=read_json("testdata/patch_request_body.json")
    token=create_token(request_context)
    print(token)
    response = request_context.patch(f"{base_url}/booking/{bookingid}",
                                     headers={"Cookie": f"token={token}"},
                                     data=partial_update_data
                                     )
    assert response.ok
    assert response.status==200

    response_body=response.json()
    for key in data.keys():
        assert key in response_body
        assert response_body

def test_full_update_booking(request_context):
    full_update_data=read_json("testdata/put_request_body.json")
    token=create_token(request_context)
    response = request_context.put(f"{base_url}/booking/{bookingid}",
                        headers={"Cookie": f"token={create_token(request_context)}"},
                        data=full_update_data
                        )
    assert response.ok
    assert response.status==200
    response_body=response.json()
    assert response_body["firstname"] == full_update_data["firstname"]
    assert response_body["lastname"] == full_update_data["lastname"]
    assert response_body["totalprice"] == full_update_data["totalprice"]
@pytest.mark.regression
def test_delete_booking(request_context):
    response=request_context.delete(f"{base_url}/booking/{bookingid}",
                                    headers={"cookie": f"token={create_token(request_context)}"}
                                    )
    assert response.ok
    assert response.status==201