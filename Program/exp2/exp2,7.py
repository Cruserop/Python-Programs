total_seconds = int(input("Enter the number of seconds: "))

hours = total_seconds // 3600  
remaining_seconds = total_seconds % 3600
minutes = remaining_seconds // 60 
seconds = remaining_seconds % 60


print(f"{total_seconds} seconds is equivalent to:")
print(f"{hours} hours, {minutes} minutes, and {seconds} seconds.")
