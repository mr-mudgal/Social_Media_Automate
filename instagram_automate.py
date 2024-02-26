from selenium.webdriver import Edge


def instagram_automate(username, password, sl):
	browser = Edge()
	browser.get('https://www.instagram.com')
	sl(10)
