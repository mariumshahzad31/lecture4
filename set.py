subjects = ["python", "java", "C++", "python", "javascript",
            "java", "python", "java", "C++", "C"]

unique_subjects = set(subjects)     
classrooms_needed = len(unique_subjects)

print(unique_subjects)         
print("Classrooms needed:", classrooms_needed)  

my_set = {(9, type(9).__name__), (9.0, type(9.0).__name__)}
print(my_set)   

my_set2 = {str(9), str(9.0)}
print(my_set2)

user1_friends = {"Ali", "Sara", "Zain", "Hina"}
user2_friends = {"Sara", "Zain", "Omar", "Fatima"}

mutual_friends = user1_friends.intersection(user2_friends)
print("Mutual friends:", mutual_friends)
