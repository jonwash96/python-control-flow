import re

# EXERCISE 0: Example
def print_greeting():
	print("\nEXERCISE 0 | Example:")
	python_is_fun = True 
	if python_is_fun:
		print("Indeed— Python is fun, except for snake_case_everything.")

print_greeting()

# EXERCISE 1: Vowel or Consinant
def check_letter():
	print("\nEXERCISE 1 | Vowel or Consinant:")
	letter = ''
	while not letter:
		letter_entered = input("Enter a letter: ").lower()
		if type(letter_entered) != type('str'):
			print("Error! input must be of type 'string'")
		elif letter_entered in ['a', 'e', 'i', 'o', 'u']:
			print(f"'{letter_entered}' is a vowel.")
			letter = letter_entered
		elif letter_entered == 'y':
			print(f"'{letter_entered}' is typically a consonant, but is sometimes considered a vowel")
			letter = letter_entered
		elif letter_entered in list('qwertyuiopasdfghjklzxcvbnm'): 
			print(f"'{letter_entered}' is a consonant.")
			letter = letter_entered
		else:
			print("Error! Enter a letter (a-Z, A-Z). Symbols and numbers are invalid.")

		
# EXERCISE 2: Old Enough to Vote?
def check_voting_eligability():
	print("\nEXERCISE 2 | Old Enough to Vote?:")
	age = ''
	choice = ''
	while not age:
		ent_age = input("Please enter your age as a number: ")
		if re.search(r'^\d+$', ent_age):
			age = int(ent_age)

	if int(age) >= 18: 
		choice = input("Your Vote Counts! Are you in favor of democracy? yes or no: ").lower()
		if choice in ['y', 'yes']: 
			print("The United States of America is a democracy.")
		elif choice in ['n', 'no', 'nope', 'nada', 'nine', 'nah', 'not really', 'Russia rocks', 'North Korea rocks', 'dictatorship', 'pass', 'idk']:
			exit()
		else: 
			print("A response has been entered.")
	else:
		print(f"You are too young to vote. Please wait {18 - age} More years.")


# EXERCISE 3v1: Calculate Dog Years (concise)
def calculate_dog_years():
	print("\nEXERCISE 3 | Calculate Dog Years (concise version, ignores irrelevant input):")
	human = input("How old is your dog in human years?: ")
	if re.search(r'\d+\s?mo', human):
		human = re.findall(r'\d+', human)[0]
	human = abs(float(human))
	dog = human <= 2 and (human * 10) or 20 + ((human - 2) * 7)
	print(f"Your dog is {dog} Years old in dog years")


# EXERCISE 3v2: Calculate Dog Years (expanded)
def calculate_dog_years_exp():
	print("\nEXERCISE 3 | Calculate Dog Years (expanded version):")
	print(" Hint: Use <# years # months> (i.e. 3y 6month) \n OR a decimal number (i.e. 0.5 for 6 months old)")
	go = ''
	while not go:
		human = input("How old is your other dog in human years?: ")

		if re.search(r'y', human):
			match = re.findall(r'(\d+)\s?y[a-z]*\s?(\d+)?\s?m?', human)
			years = match[0][0] or 0
			months = match[0][1] or 0
			human = int(years) + float(months) / 12
		elif re.search(r'\d+\s?mo', human):
			match = re.findall(r'\d+', human)[0]
			human = match / 12

		human = float(human)

		if human > 0:
			if human <= 2: 
				dog = (human * 10)
				break
			else:
				dog = 20 + ((human - 2) * 7)
				break

	print(f"Your dog is {int(dog)} Years, {int(float('.'+str(dog).split('.')[1]) * 12)} Months old in dog years")


# EXERCISE 4: Weather Advice
def weather_advice():
	print("\nEXERCISE 4 | Weather Advice")
	def yes(val): return True if val == 'yes' else False 
	cold = None
	raining = None

	while not cold:
		ent_cold = input("Is is cold? (yes or no): ")
		if re.search(r'yes|no', ent_cold): cold = ent_cold
	while not raining:
		ent_raining = input("Is is raining? (yes or no): ")
		if re.search(r'yes|no', ent_raining): raining = ent_raining

	if yes(cold) and yes(raining): print("Wear a waterproof coat.")
	elif yes(cold) and not yes(raining): print("Wear a warm coat.")
	elif not yes(cold) and yes(raining): print("Carry an umbrella.")
	elif not yes(cold) and not yes(raining): print("Wear light clothing.")


# EXERCISE 5: What's the Season
def determine_season():
	print("\nEXERCISE 5 | What's the Season")
	months = ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"]
	month = ''
	month_int = 0
	season = ''
	date = 0

	while month not in months:
		ent_month = input("Enter 3 letters for the name of a month (i.e. 'oct'): ").lower()
		month = re.sub(r'[^a-zA-Z]', '', ent_month)

		if re.search(r'\d+', ent_month): 
			date = int(re.sub(r'[^0-9]', '', ent_month))

		if month not in months: 
			print("Error! Invalid month. Please enter a valid month.")
			date = 0

	month_int = (months.index(month) + 1) * 1000

	while not date:
		ent_date = input("Enter the date: ")
		if re.search(r'\d+', ent_date): 
			date = int(re.findall(r'\d+', ent_date)[0])

	if month_int + date >= 12021 or month_int + date <= 3019:
		season = "Winter"
	if month_int + date >= 3019 and month_int + date <= 6020:
		season = "Spring"
	if month_int + date >= 6021 and month_int + date <= 9021:
		season = "Summer"
	if month_int + date >= 9021 and month_int + date <= 12020:
		season = "Autumn"
		
	print(f"{month} {date} is in the {season}.")


# EXERCISE 6: Number Guessing Game
def number_guessing_game():
	print("\nEXERCISE 6 | Number Guessing Game")
	count = 0
	super_secret_number = 69
	message = "Guess a number between 0 & 138: "
	while count < 5:
		ent = input(message)
		if re.search(r'\d+', ent):
			ent = int(re.sub(r'[^0-9]', '', ent))
			if ent == super_secret_number:
				print("\nCongratulations! You Win! Your prize is this extremely rare, highly coveted, MMXXVI statement, which translates to 'gratulon' in Esperanto!")
				break
			else: 
				if count == 3: message = "Final Chance! "
				if ent < super_secret_number: print(" Hint: Aim a bit higher.")
				if ent > super_secret_number: print(" Hint: Aim a bit lower.")
		else: print("Invalid Character!")
		count += 1


# RUN
def list():
	print("\nMENU\nType the corresponding identifier to run a function.")
	print("\n1: EXERCISE 1 | Vowel or Consinant")
	print("2: EXERCISE 2 | Old Enough to Vote?")
	print("3: EXERCISE 3 | Calculate Dog Years (concise)")
	print("3a: EXERCISE 3v1 | Calculate Dog Years (expanded)")
	print("4: EXERCISE 4 | Weather Advice")
	print("5: EXERCISE 5 | What's the Season")
	print("6: EXERCISE 6 | Number Guessing Game")
	print("all: All in order")
	print("q: quit")

list()

while True:
	goto = input("\nHint: Type 'menu' to list options\nWhich exercise would you like to view? ")
	match goto:
		case 'q': exit()
		case 'menu': list()
		case 'list': list()
		case '1': check_letter()
		case '2': check_voting_eligability()
		case '3': calculate_dog_years()
		case '3a': calculate_dog_years_exp()
		case '4': weather_advice()
		case '5': determine_season()
		case '6': number_guessing_game()
		case 'all': 
			check_letter()
			check_voting_eligability()
			calculate_dog_years()
			calculate_dog_years_exp()
			weather_advice()
			determine_season()
			number_guessing_game()