from selenium.webdriver import Edge
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait as WDW

browser = None


def login_for_none(username, password, sl):
	global browser
	browser = Edge()
	browser.get('https://www.instagram.com')
	sl(1)
	WDW(browser, 10).until(EC.presence_of_element_located((By.XPATH, "//input[@name='username']"))).send_keys(username)  # Send username
	sl(1)
	WDW(browser, 10).until(EC.presence_of_element_located((By.XPATH, "//input[@name='password']"))).send_keys(password)  # Send password
	sl(1)
	WDW(browser, 10).until(EC.presence_of_element_located((By.XPATH, "//body/div/div/div/div/div/div/div/section/main[@role='main']/article/div/div/div/form[@method='post']/div/div[3]"))).click()
	# Hit Login Button
	sl(1)
	WDW(browser, 10).until(EC.presence_of_element_located((By.XPATH, "/html[1]/body[1]/div[2]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div[1]/div[2]/section[1]/main[1]/div[1]/div[1]/div[1]/div[1]/div[1]"))).click()  # Save Info Pop-up
	sl(1)
	WDW(browser, 20).until(EC.presence_of_element_located((By.XPATH, "/html[1]/body[1]/div[3]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[3]/button[2]"))).click()
	# Allow Notification

	return 'logged-in'


def check_follow_status():
	global browser
	status = WDW(browser, 10).until(EC.presence_of_element_located((By.XPATH, "/html[1]/body[1]/div[2]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div[1]/div[2]/div[2]/section[1]/main[1]/div[1]/header[1]/section[1]/div[1]/div[2]/div[1]/div[1]/button[1]/div[1]/div[1]")))
	# Finding the follow button
	if status.text == 'Follow':
		return ['user-not-follow', status]
	else:
		return ['user-already-followed', status]


def find_user(sl, user_to_un_follow):
	global browser
	sl(2)
	WDW(browser, 10).until(EC.presence_of_element_located((By.XPATH, "//body/div/div/div/div/div/div/div/div/div/div/div/div/div/div/div[2]/span[1]/div[1]/a[1]/div[1]"))).click()  # Search Button
	sl(2)
	search = WDW(browser, 10).until(EC.presence_of_element_located((By.XPATH, "//input[@placeholder='Search']")))  # Search Input Field
	search.send_keys(user_to_un_follow)
	sl(2)
	element = WDW(browser, 10).until(EC.presence_of_element_located((By.XPATH, "//body/div/div/div/div/div/div/div/div/div/div/div/div/div/div/div/div/div/div/div/a[1]/div[1]"))) or None  # If
	# there is any
	# search result

	if element:
		sl(1)
		element.click()  # Click the first result
		sl(4)
		user_to_un_follow_confirm = WDW(browser, 10).until(EC.presence_of_element_located((By.CSS_SELECTOR, "h2[dir='auto']"))).text  # Is the user to be followed is the correct user
		if user_to_un_follow_confirm != user_to_un_follow:
			return 'user-does-not-exist'
		else:
			return 'user-does-exist'
	else:
		return 'user-does-not-exist'


def follow_user(username, password, sl, user_to_follow):
	global browser
	if browser is None:
		login_r = login_for_none(username, password, sl)
		if login_r != 'logged-in':
			return login_r

	find_User = find_user(sl, user_to_follow)
	if find_User != 'user-does-exist':
		print(find_User)

	follow_r = check_follow_status()
	if follow_r[0] == 'user-not-follow':
		follow_r[1].click()
		print(follow_r[0])  # To-Do: Give Notification here
	elif follow_r[0] == 'user-already-followed':
		print(follow_r[0])  # To-Do: Give Notification here

	while True:
		further_action = input('Do More Actions? Y/N: ').lower()
		if further_action == 'y':
			return 'do-more-actions'
		elif further_action == 'n':
			browser.close()
			return 'go-to-main_menu'
		else:
			print('Invalid Input, Enter Y/N Only!')


def unfollow_user(username, password, sl, user_to_unfollow):
	global browser
	if browser is None:
		login_r = login_for_none(username, password, sl)
		if login_r != 'logged-in':
			return login_r

	find_User = find_user(sl, user_to_unfollow)
	if find_User != 'user-does-exist':
		print(find_User)

	follow_r = check_follow_status()
	if follow_r[0] == 'user-already-followed':
		follow_r[1].click()
		sl(2)
		WDW(browser, 10).until(EC.presence_of_element_located((By.XPATH, "/html[1]/body[1]/div[6]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div[1]/div[2]/div[1]/div[1]/div[1]/div[8]/div[1]/div[1]/div[1]/div[1]/div[1]/div[1]"))).click()
		print(follow_r[0])  # To-Do: Give Notification here
	elif follow_r[0] == 'user-not-follow':
		print(follow_r[0])  # To-Do: Give Notification here

	while True:
		further_action = input('Do More Actions? Y/N: ').lower()
		if further_action == 'y':
			return 'do-more-actions'
		elif further_action == 'n':
			browser.close()
			return 'go-to-main_menu'
		else:
			print('Invalid Input, Enter Y/N Only!')


def just_login(username, password, sl):
	global browser
	if browser:
		login_r = login_for_none(username, password, sl)
		if login_r == 'logged-in':
			return login_r

	while True:
		further_action = input('Do More Actions? Y/N: ').lower()
		if further_action == 'y':
			return 'do-more-actions'
		elif further_action == 'n':
			browser.close()
			return 'go-to-main_menu'
		else:
			print('Invalid Input, Enter Y/N Only!')


def instagram_automate(username, password, sl, sys):
	global browser
	sys('clear')

	choice = int(input('Instagram Action You want to Automate:\n1. Login to Instagram\n2. Follow User\n3. Unfollow User\nChoice ->  '))

	if choice == 1:
		response = just_login(username, password, sl)
		if response == 'do-more-actions':
			instagram_automate(username, password, sl, sys)
		else:
			return response
	elif choice == 2:
		user_to_follow = input('Enter the user you want to follow: ')
		response = follow_user(username, password, sl, user_to_follow)
		if response == 'do-more-actions':
			instagram_automate(username, password, sl, sys)
		else:
			return response
	elif choice == 3:
		user_to_unfollow = input('Enter the user you want to unfollow: ')
		response = unfollow_user(username, password, sl, user_to_unfollow)
		if response == 'do-more-actions':
			instagram_automate(username, password, sl, sys)
		else:
			return response
