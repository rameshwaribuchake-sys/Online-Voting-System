from db_connect import connect_db

print("Main file started")

# ================= LOGIN AND VOTE FUNCTION =================

def login_and_vote():
    print("Login function started...")
    
    conn = connect_db()
    if conn is None:
        print("Database connection failed!")
        return

    cursor = conn.cursor()

    email = input("Enter Email: ")
    password = input("Enter Password: ")

    try:
        # Check voter login
        query = "SELECT voter_id, name FROM voter WHERE email=%s AND password=%s"
        cursor.execute(query, (email, password))
        result = cursor.fetchone()

        if result is None:
            print("Invalid Email or Password!")
            return

        voter_id = result[0]
        voter_name = result[1]

        print(f"\nWelcome {voter_name}!")

        # Check if already voted
        check_query = "SELECT * FROM vote WHERE voter_id=%s"
        cursor.execute(check_query, (voter_id,))
        already_voted = cursor.fetchone()

        if already_voted:
            print("You have already voted!")
            return

        # Show candidates
        print("\nCandidates List:")
        cursor.execute("SELECT * FROM candidate")
        candidates = cursor.fetchall()

        for c in candidates:
            print(f"{c[0]}. {c[1]} ({c[2]})")

        candidate_id = int(input("Enter Candidate ID to vote: "))

        # Insert vote
        insert_query = "INSERT INTO vote (voter_id, candidate_id) VALUES (%s, %s)"
        cursor.execute(insert_query, (voter_id, candidate_id))
        conn.commit()

        print("Vote Cast Successfully!")

    except Exception as e:
        print("Error:", e)

    finally:
        conn.close()


# ================= SHOW RESULTS FUNCTION =================

def show_results():
    conn = connect_db()
    if conn is None:
        print("Database connection failed!")
        return

    cursor = conn.cursor()

    try:
        query = """
        SELECT candidate.name,
               COUNT(vote.candidate_id) AS total_votes
        FROM candidate
        LEFT JOIN vote
        ON candidate.candidate_id = vote.candidate_id
        GROUP BY candidate.candidate_id
        ORDER BY total_votes DESC
        """

        cursor.execute(query)
        results = cursor.fetchall()

        print("\n--- Election Results ---")
        for r in results:
            print(f"{r[0]} - {r[1]} votes")

    except Exception as e:
        print("Error:", e)

    finally:
        conn.close()


# ================= MAIN MENU =================

while True:
    print("\n===== ONLINE VOTING SYSTEM =====")
    print("1. Login and Vote")
    print("2. Show Results")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        login_and_vote()
    elif choice == "2":
        show_results()
    elif choice == "3":
        print("Thank You!")
        break
    else:
        print("Invalid Choice! Please try again.")