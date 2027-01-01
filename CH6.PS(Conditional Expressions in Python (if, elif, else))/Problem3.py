## Detect Spam Comments
#Spam keywords:
# Make a lot of money
# Buy now
# Subscribe this
# Click this


comment = input("Enter your comment: ")

if ("make a lot of money" in comment.lower()
    or "buy now" in comment.lower()
    or "subscribe this" in comment.lower()
    or "click this" in comment.lower()):

    print("This is a SPAM comment")

else:
    print("This is NOT a spam comment")