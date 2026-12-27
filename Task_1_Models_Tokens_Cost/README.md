WEEK 4 – TASK 1
Models, Tokens and Cost
1. Objective

The objective of this task is to understand foundation models, tokenization, context windows and LLM pricing. We compare popular LLM families and calculate estimated API costs.

2. Technologies Used
Python
tiktoken
OpenAI tokenizer
CSV
VS Code
3. Model Comparison

The following LLM families were studied:

Model Family	Owner	Weights	Strengths
GPT	OpenAI	Closed	Reasoning, coding and structured output
Claude	Anthropic	Closed	Writing, reasoning and coding
Llama	Meta	Open weights	Customization and self-hosting
Gemini	Google	Closed	Multimodal processing and long context

Note: Context windows vary by individual model and version. Consult official model documentation for exact limits.

4. Token Counting

Token counting was performed using the tiktoken Python library.

Five types of text were tested:

Sentence
Paragraph
Page
JSON
Tamil sentence

Words per token was calculated using:

Words per Token = Total Words / Total Tokens

5. Context Window

The texts were checked against two context-window sizes:

8K tokens
128K tokens

All five sample texts fit within both context windows based on the recorded token counts.

6. Cost Calculation

The function estimate_cost(input_tokens, output_tokens, price_in, price_out) was implemented.

Example assumptions:

Daily chats: 1,000
Input tokens per chat: 1,500
Output tokens per chat: 400
Input price: $0.75 per million tokens
Output price: $4.50 per million tokens

Daily input tokens = 1,500,000

Daily output tokens = 400,000

Daily estimated cost = $2.925

Monthly estimated cost (30 days) = $87.75

Prices are illustrative assumptions and depend on the selected model and provider pricing.

7. Model Recommendations

Public Customer Support Bot: A suitable hosted GPT model is recommended because of its reasoning, structured output and API integration capabilities.

Private On-Premise Tool: Meta Llama is recommended because its open weights allow organizations to host and customize a model on their own infrastructure, subject to its license and hardware requirements.

8. Conclusion

This task demonstrated how different LLM families work, how text is converted into tokens, how context windows affect input size and how API usage costs can be estimated.