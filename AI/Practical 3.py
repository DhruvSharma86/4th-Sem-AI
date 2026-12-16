"""**Create a "Dictonary" that stores 5 AI terms and their definations.
 Allow the user to type a term to "Look up the defination."**"""
 
 di = {
  "AI" : "The capability of computer systems to perform tasks that typically require human intelligence.",

  "ML": "A subset of AI where systems learn patterns from data rather than relying purely on hard-coded rules.",

  "Generative AI": "AI focused on creating new content—such as text, images, music, or video—based on what it has learned.",

  "Agentic AI": "Systems set up to take actions or complete multi-step tasks toward a goal, sometimes using other apps or tools.",

  "Automation" : "using technology, software, or machines to do tasks and run processes with little to no human help."
}
j = 0
print("Which term related to AI you want defination of?")
for i in di:
  j += 1
  print(f"{j}] {i}")
try:
  a = input('Enter the term : ')
  print(f"{a} : {di[a]}")

except :
  print("Enter from the given option")