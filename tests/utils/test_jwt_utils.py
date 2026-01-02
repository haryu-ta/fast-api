import pytest
from app.utils.jwt_utils import create_access_token, verify_token


def test_create_access_token():
    data = {"sub": "testuser", "id": "special_token"}
    jwt = create_access_token(data)
    print(jwt)
    assert jwt is not None


def test_verify_token():
    sub = "special_user"
    id = "20251231"
    data = {"sub": sub, "id": id}
    ## 時限があるのでエラーになる可能性あり
    payload = verify_token(create_access_token(data))
    assert payload["sub"] == sub
    assert payload["id"] == id


## 例外系
def test_verify_token_invalid_token():
    try:
        token = "pjJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJ0ZXN0dXNlciIsImlkIjoic3BlY2lhbF90b2tlbiIsImV4cCI6MTc2NzE2NDkyM30.bnaxe7de8MBHfDmeKQT15CTBkV1m2YTGbbv9-YoZ-RE"
        payload = verify_token(token)
    except Exception as e:
        assert str(e) == "Invalid token"


def test_verify_token_invalid_token2():
    token = "pjJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiJ0ZXN0dXNlciIsImlkIjoic3BlY2lhbF90b2tlbiIsImV4cCI6MTc2NzE2NDkyM30.bnaxe7de8MBHfDmeKQT15CTBkV1m2YTGbbv9-YoZ-RE"
    with pytest.raises(Exception) as excinfo:
        verify_token(token)
    assert str(excinfo.value) == "Invalid token"
