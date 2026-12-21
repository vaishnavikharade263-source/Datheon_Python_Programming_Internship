# Rule-Based Terminal Chatbot

A terminal chatbot that answers questions about business hours, internship submission, and certificates. It understands typos and common greetings, and it exits cleanly when you type `bye`, `quit`, or `exit`.

## Features

- **Greetings:** replies to hello, hi, hey, and similar words with a friendly message.
- **FAQ answers:** answers questions about:
  - business hours
  - submitting an internship project
  - when certificates are issued
- **Typo tolerance:** uses `difflib` to match misspelled words, such as "sumbit" or "recive", with a similarity cutoff of 0.8.
- **Fallback:** replies with a "Sorry" message when no topic matches.
- **Clean exit:** type `bye`, `quit`, or `exit` in any letter case to stop.

## Files

- `chatbot.py`: the chatbot program
- `sample_faq.json`: the greetings and FAQ answers the bot uses

## How to run

1. Keep `chatbot.py` and `sample_faq.json` in the same folder.
2. Run the program with `python chatbot.py`.
3. Type a question at the `You:` prompt and press Enter.
4. Type `bye` to stop.

Example:

```
You: what are your hours
Bot: We operate Monday through Friday from 9:00 AM to 6:00 PM IST.
You: sumbit my project
Bot: You can submit your public GitHub repository link through your Student Workspace.
You: bye
```

## What I learned

- Loading a JSON file with `open()` and `json.load()`
- Using lists and dictionaries to organise keywords and answers
- Cleaning user input with `strip()` and `lower()`
- Using a `while` loop with `break` to keep a conversation going
- Using a `found` flag so each question gets only one answer
- Splitting input into words with `split()`
- Matching misspelled words with `difflib.get_close_matches`
- Choosing a similarity cutoff and testing it for false matches

## Limitations

- Matching is keyword-based, so questions with unusual wording may get the fallback message.
- Multi-word phrases like "good morning" depend on exact matching.
- Answers come only from `sample_faq.json`, so updating the bot means editing that file.
  
## How it works

1. The bot asks for input and cleans it by removing spaces and making it lowercase.
2. If the input is an exit word (`bye`, `quit`, or `exit`), the bot stops.
3. The input is split into words. Each word is compared with the keyword lists using `difflib`, so misspellings still match.
4. If a topic matches, the bot prints the answer from `sample_faq.json`.
5. If a greeting matches, the bot replies with a friendly message.
6. If nothing matches, the bot prints a "Sorry" message.
