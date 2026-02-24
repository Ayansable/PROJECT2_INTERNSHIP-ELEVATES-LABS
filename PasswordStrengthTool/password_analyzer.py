from zxcvbn import zxcvbn

password = input("Enter password: ")
result = zxcvbn(password)

print("Score:", result['score'])
print("Crack Time:", result['crack_times_display']['offline_slow_hashing_1e4_per_second'])

