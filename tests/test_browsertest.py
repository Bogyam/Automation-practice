import pytest

@pytest.fixture
def browser():
    return "chrome"
@pytest.mark.parametrize("url",["goole.com","amazom.com"])
def test_url(browser,url):
    assert isinstance(url,str)
    print("url",url)
