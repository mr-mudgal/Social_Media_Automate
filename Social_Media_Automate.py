try:
	from connect_to_mongodb import connect_to_mongodb

	print(connect_to_mongodb('Bilal Saeed', '1234'))

except ConnectionError as CNR:
	print(CNR)
