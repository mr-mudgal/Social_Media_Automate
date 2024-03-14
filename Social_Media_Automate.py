from getpass import getpass as gp
from os import system as sys
from time import sleep as sl

from connect_to_mongodb import connect_to_mongodb as get_user_details
from instagram_automate import instagram_automate


def get_social_media_to_automate(your_social_media):
	sys('clear')
	print(f'''\tWelcome to Social Media Automate Software!

Please choose Social Media you want to Automate from your registered social media:''')
	for social_media in your_social_media:
		print(f"{your_social_media.index(social_media) + 1}. {social_media['sm_name']}")
	try:
		option = int(input("Choice ->  "))

		return (your_social_media[option - 1]['sm_name']).lower(), your_social_media[option - 1]['sm_username'], your_social_media[option - 1]['sm_password']

	except ValueError:
		print("Invalid input, Enter Only Numbers.")
		sl(2)
		get_social_media_to_automate(your_social_media)
	except IndexError:
		print('Invalid input, Enter Only Numbers that are being displayed above.')
		sl(2)
		get_social_media_to_automate(your_social_media)


def begin_this_social_media(sm_details):
	if sm_details[0] == 'instagram':
		try:
			return instagram_automate(sm_details[1], sm_details[2], sl, sys)

		except IndexError:
			print('Invalid input, Enter Only Numbers that are being displayed above.')
	elif sm_details[0] == 'twitter':
		print('Twitter script begins')


try:
	while True:
		sys('clear')
		full_name = input('Enter your Full Name: ')
		app_key = gp('Enter your App Key: ')
		user_details = get_user_details(full_name, app_key)

		if user_details:
			response = begin_this_social_media(get_social_media_to_automate(user_details['social_medias']))
			if response == 'go-to-main_menu':
				get_social_media_to_automate(user_details['social_medias'])
			else:
				print(response)
		else:
			sys('clear')
			print('User with such credentials does not exist!\nRetry with correct credentials.')
			sl(2)

except ConnectionError as CNR:
	print(CNR)
