# AI USE LOG

<!-- SECB3203 prompt log. Policy: PROPOSED - for approval by the SECB3203 course team before circulation to students. Fill in, then run: python tools/check_ai_log.py AI_USE_LOG.md --assessment <key> -->

- Course: SECB3203
- Assessment: Lab 8
- Student name: MINDY NG YU FANG
- Matric no: A24CS0267
- Group ID: n/a
- AI level: 1
- Tools cited: UTM format, OpenAI (2026). ChatGPT (GPT-6). Retrieved 13 December 2026 from https://chatgpt.com

## Declaration (tick exactly one)

- [ ] NIL RETURN: I did not use any generative AI tool for this assessment.
- [X] I used AI. Every interaction that influenced my work is logged below. The log is true and complete.

## Entry 1

- Date: 13 DECEMBER 2026, 10:05am
- Tool: OpenAI (2026). ChatGPT (GPT-6). Retrieved 13 December 2026 from https://chatgpt.com
- Purpose: explain and hint
- Prompt: guide me this lab and give my hint
- Output: ChatGPT explained the Lab 8 requirements and guided me through T1 to T5 step by step. It explained NumPy concepts such as axis, broadcasting, CPM, logarithmic transformation, Z-scores, variance and testing. It provided hints and small examples to help me understand each task
- Verified by: Compared the explanations with the Lab 8 student brief and tried the suggested concepts in my Python code
- My change: I wrote the functions myself using the explanations and hints
- Used in: src/arrays.py

## Entry 2

- Date: 13 DECEMBER 2026, 12.36pm
- Tool: OpenAI (2026). ChatGPT (GPT-6). Retrieved 13 December 2026 from https://chatgpt.com
- Purpose: explain
- Prompt: explain the code ranking = np.argsort(-variance, kind='stable') 
- Output: ChatGPT explained that np.argsort() returns the indices that sort an array. The negative sign (-variance) makes the sorting order descending, placing genes with the highest variance first. The kind="stable" option preserves the original order when two genes have equal variance
- Verified by: Checked the explanation using the example variance array and compared the returned indices with the expected descending order
- My change: I understood the sorting process and kept np.argsort(-variance, kind="stable") in my Task 4 implementation
- Used in: src/arrays.py – top_variable()

## Entry 3

- Date: 13 DECEMBER 2026, 12.42pm
- Tool: OpenAI (2026). ChatGPT (GPT-6). Retrieved 13 December 2026 from https://chatgpt.com
- Purpose: explain
- Prompt: "B" (My answer to ChatGPT's question about the purpose of np.argsort(-variance, kind="stable").)
- Output: ChatGPT explained that np.argsort() returns the indices that sort an array. The negative sign makes the sorting order descending, so genes with the highest variance appear first. The kind="stable" argument preserves the original order when two genes have equal variance
- Verified by: Used the example variance = np.array([2, 10, 5]) and checked that the returned ranking was [1, 2, 0]
- My change: I used the explanation to understand the sorting operation and kept np.argsort(-variance, kind="stable") in my own implementation
- Used in: src/arrays.py – top_variable()

