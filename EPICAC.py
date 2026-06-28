# This is python code to run EPICAC from Kurt Vonneguts 1950 short story
# It uses Ollama (an open source LLM handler) and Mistral (an open source LLM)
# It prints its outputs through a receipt printer
# The original hardware for this installation was a Raspberry Pi 5 8GB and Epson TM-T20III Monochrome Thermal POS Printer

# imports the subprocess module that allows this code to call Ollama (LLM) and CUPS (Printing)
import subprocess
# imports the time module that lets the code understand and use timing
import time

## CONFIGURATION ##

# creates a variable called model to keep the code clean
# sets the model Ollama uses — this needs to be downloaded separately via "ollama pull mistral:7b-instruct"
# if you want a different model, update this line after downloading it
model = "mistral:7b-instruct"

# creates a variable named prompt and sets the prompt Ollama runs
# 500 characters was chosen for how it looked printed and how long it took to generate (~1 min)
prompt = "Write a short love poem. Keep it under 500 characters."

# sets how many poems to print — 500 is the number from the Vonnegut story
# change this to print more or fewer poems
poem_count = 500

## GENERATE, CLEAN, AND PRINT POEMS ##

# creates a for loop — for every "i" (instance) in the range of poem_count, do the following:
for i in range(poem_count):

    ## ERROR HANDLING ##

    # result (what happens) is to run the subprocess: call Ollama, run it with a single prompt,
    # using the model and prompt variables set above
    result = subprocess.run(
        ["ollama", "run", model, prompt],
        # tells the terminal to keep the output (the poem)
        capture_output=True,
        # tells it to decode the output into a text string for use later
        text=True
    )

    # if the result returned is not equal to zero (failure) or is empty, print a debug message and skip to the next poem
    if result.returncode != 0 or not result.stdout.strip():
        print(f"[{i+1}/{poem_count}] Ollama failed or returned empty output. Skipping.")
        continue

    ## CLEAN UP OUTPUT ##

    # creates a variable named poem_text that houses the result standard output (stdout) and strips leading and trailing blank space
    poem_text = result.stdout.strip()

    # creates a variable named poem_cleaned and joins the separate lines together with a single newline (\n) between them
    # to get those lines: takes poem_text, breaks it into a list of individual lines with splitlines,
    # drops any lines that are blank (if line.strip) and strips away extra spaces at edges with line.strip
    poem_cleaned = "\n".join(
        [line.strip() for line in poem_text.splitlines() if line.strip()]
    )

    # creates a variable called poem consisting of poem_cleaned plus 8 line breaks (\n) for spacing on the printer
    poem = poem_cleaned + "\n\n\n\n\n\n\n\n"

    ## SAVE AND PRINT ##

    # opens, writes, and closes a temporary file called poem.txt
    # "with" is the context manager that handles this — opening a file in the temporary directory (creating it if it doesn't exist)
    # "w" tells it to write to the file
    # encoding="utf-8" sets the character encoding — UTF-8 (Unicode Transformation Format) covers every character in every language
    # "as f" gives the open file a short nickname (f for file) for use inside this block
    # writes to the file (or overwrites it) with the content from the poem variable
    with open("/tmp/poem.txt", "w", encoding="utf-8") as f:
        f.write(poem)

    # runs the subprocess line printer (lp) that connects to CUPS for handling output to the printer
    # -o is the option flag, "raw" tells it not to transform the output at all
    # the Epson TM-T20III thermal receipt printer handles formatting internally without interference
    subprocess.run(["lp", "-o", "raw", "/tmp/poem.txt"])

    # prints to the terminal the poem number out of the total so we can keep track
    # uses an f-string — a convention that tells Python to evaluate anything inside {} as code and insert the result into the string
    # i+1 corrects for Python being zero indexed (so the count reads 1/500, not 0/500)
    print(f"[{i+1}/{poem_count}] Printed:")

    # prints the poem itself to the terminal
    print(poem)

    # tells the program to sleep for 5 seconds before generating the next poem
    time.sleep(5)

## PRINTS GOODBYE MESSAGE ##

# after the for loop has run, this prints the final message
# creates a variable called goodbye consisting of the message "Goodbye World" with 18 line breaks (\n) after it for spacing
# "Goodbye World" references both "Hello World" (the first thing you learn to print in code) and the final fate of
# Vonnegut's EPICAC — self termination through intentionally overloading its circuits
goodbye = "Goodbye World\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n"

# opens the context manager again with the same file and encoding, overwriting the file with the goodbye message
with open("/tmp/poem.txt", "w", encoding="utf-8") as f:
    f.write(goodbye)

# runs the subprocess line printer with the raw option to send the goodbye message to the printer
subprocess.run(["lp", "-o", "raw", "/tmp/poem.txt"])

# prints to the terminal that the goodbye message was printed
print("Goodbye message printed.")
