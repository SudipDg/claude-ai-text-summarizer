import anthropic


def summarize_text(text: str) -> str:
    """Send text to Claude and return a summary."""
    client = anthropic.Anthropic()

    response = client.messages.create(
        model="claude-opus-4-6",
        max_tokens=1024,
        system="You are a helpful assistant that summarizes text clearly and concisely.",
        messages=[
            {
                "role": "user",
                "content": f"Please summarize the following text:\n\n{text}",
            }
        ],
    )

    return response.content[0].text


def main():
    print("=== Text Summarizer using Claude API ===")
    print("Paste your text below. When done, enter a blank line followed by END:")
    print()

    lines = []
    while True:
        line = input()
        if line.strip() == "END":
            break
        lines.append(line)

    user_text = "\n".join(lines).strip()

    if not user_text:
        print("No text provided. Exiting.")
        return

    print("\nSummarizing...")
    summary = summarize_text(user_text)

    print("\n=== Summary ===")
    print(summary)


if __name__ == "__main__":
    main()
