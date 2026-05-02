# Employee Account Generator
# Creates usernames and emails from a list of employee names

# ================================
# USER INPUT SECTION (EDIT BELOW) 
# ================================

domain = "business.com"   # <-- Put your company domain here (ex: company.com)

def email_generator(name):
    split_name = name.split()

    if len(split_name) != 2:
        return "Invalid name"

    email = split_name[0].lower() + "." + split_name[1].lower() + "@" + domain
    return email



def username_generator(name):
    split_name = name.split()

    if len(split_name) != 2:
        return "Invalid name" 
    
    first_letter = split_name[0][0].lower()
    last_name = split_name[1].lower()
    username = first_letter + last_name
    return username

# Adds a space in terminal before information

print()

#provide list for function
names = [ "Liam Carter",
    "Ava Thompson",
    "Noah Bennett",
    "Emma Collins",
    "Cher",
    "Ethan James Walker",
    "Olivia3 Smith",
    "Lucas@ Brown"]


used_usernames = []


for name in names:
    username = username_generator(name)

    split_name = name.split()
    
    if not all(part.isalpha() for part in split_name):
        print("Error: You must only enter letters ->", name)
        print("------------------------------------------------")
        print()
        continue


# Handles Invalid Names
    if username == "Invalid name":
        print("Error: You must enter only a first and last name ->", name)
        print("------------------------------------------------")
        print()
        continue


# Handles Duplicates
    if username in used_usernames:
         count = 2
         new_username = username + str(count) 

         while new_username in used_usernames:
             count += 1
             new_username = new_username + str(count)

         username = new_username

    used_usernames.append(username)                                           



    print("Username:",username)

    print("Email:", email_generator(name))

    print("------------------------------------------------")

    print()
