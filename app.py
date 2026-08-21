print("Welcome to Book Recommendation System")
print("Let's find a book for you!")
genre = input("What type of book do you like? ")

print("You selected:", genre)
if genre.lower() == "romantic":
    print("💖 Recommended Book: The Fault in Our Stars")
elif genre.lower() == "comedy":
    print("😂 Recommended Book: Diary of a Wimpy Kid")
elif genre.lower() == "horror":
    print("👻 Recommended Book: Dracula")
elif genre.lower() == "motivational":
    print("💪 Recommended Book: Atomic Habits")
elif genre.lower() == "fantasy":
    print("🪄 Recommended Book: Harry Potter")
else:
    print("📚 Sorry! No recommendation found.")