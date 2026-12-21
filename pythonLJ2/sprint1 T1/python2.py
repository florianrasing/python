space = 15
files = 0
# moeilijkste was dat ik vergeten was dat {} niet nodig is.
if space < 20:
    print("disk almost full")
    if files > 0: 
        print("closing open files")
        
else:
    print("Enough space")

print("Check finished")