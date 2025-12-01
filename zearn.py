from requests import Session
from bs4 import BeautifulSoup as bs
import time
with Session() as s:
    user_agent = {'User-agent': 'ahsdfasdf'}
    site = s.get("https://www.zearn.org/")
    bs_content = bs(site.content, "html.parser")
    token = bs_content.find("meta", {"name":"csrf-token"})["content"]
    domain = bs_content.find("meta", {"name":"p:domain_verify"})["content"]
    login_data = {"user[login]":"John","user[password]":"00000", "authenticity_token":token, "p:domain_verify": domain}
    s.post("https://www.zearn.org/users/sign_in",login_data)
    home_page = s.get("https://www.zearn.org/", headers = user_agent)
    print(home_page.request.headers)
    time.sleep(1)
    bs_content = bs(home_page.content, "html.parser")
    print(bs_content.text)
