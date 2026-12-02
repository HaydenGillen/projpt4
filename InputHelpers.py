def get_user_choice(options):
	""" 
	Gets the operation the user wants to perform 
	Returns:
		choice: the number corresponding to the operation
	"""
	choice = -1
	min_choice = min(options.keys())
	max_choice = max(options.keys())

	print("\nWhat operation would you like to perform?")
	for key, value in options.items():
		print(f"  {key}. {value}")
		
	while choice < min_choice or choice > max_choice:
		choice = prompt_for_int(f"Enter the number between {min_choice} and {max_choice} corresponding to your choice: ")

	return choice


def prompt_for_string(prompt):
	""" 
	Reads a string from the user 
	Returns:
		the string entered
	"""
	return input(prompt).strip()


def prompt_for_int(prompt):
	""" 
	Reads an int from the user 
	Returns:
		the int entered
	"""
	value = None
	while value is None:
		try:
			value = int(input(prompt))
		except ValueError:
			print("Please enter an int.")

	return value


def prompt_for_float(prompt):
	""" 
	Reads a float from the user 
	Returns:
		the float entered
	"""
	value = None
	while value is None:
		try:
			value = float(input(prompt))
		except ValueError:
			print("Please enter a float.")
	return value
