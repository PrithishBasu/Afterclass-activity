# ================================
# SCHOOL CLUB MEMBER BADGE
# ================================

# ---------- PART 1: member details ----------
# YOUR CODE HERE
# Ask for the member name and the club name with input().
# Save each answer in its own variable.

# ---------- PART 2: data types ----------
# YOUR CODE HERE
# Make member_number = 8, points = 9.5 and is_active = True.
# Print each one with its data type, using type().

# ---------- PART 3: badge code ----------
# YOUR CODE HERE
# Join: the first 3 letters of the name,
#       the last letter of the club,
#       and the member number turned into text.
# Save it in badge_code and print it.

# ---------- PART 4: final badge ----------
print("===== CLUB BADGE =====")
# YOUR CODE HERE
# Print four lines: Member, Club, Code and Points | Active.
# Join the words and the values with +.

person_name= input("enter your name: ")
club_name= input("enter the name of your club: ")
member_number = 8
points= 9.5
is_active= True
print("Member number: ", member_number, "->", type(member_number))
print( "Points: ", points, "->",type(points))
print("Active status: ", is_active, "->",type(is_active))
badge_code= person_name[0:3] + club_name[-1:]
print("Badge code: ",badge_code)
print("====CLUB MEMBER BADGE===")
print("Member: ", person_name)
print("Club: ", club_name)
print("Member code: ", badge_code)
print("Points: ", points, "|", "Active: ", is_active)