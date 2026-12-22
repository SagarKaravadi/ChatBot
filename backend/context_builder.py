def build_context(results):

    # STEP 1: Create an empty list
    context_parts = []

    # STEP 2: Loop through retrieved results
    for i, result in enumerate(results, start=1):

        # STEP 3: Get original text
        content = result.get("content", "").strip()

        # STEP 4: Get source metadata
        metadata = result.get("metadata", {})
        source = metadata.get("source", "Unknown")

        # STEP 5: Add text and source to the list
        if content:
            context_parts.append(
                f"[Source {i}: {source}]\n{content}"
            )

    # STEP 6: Combine all chunks into one string
    context = "\n\n".join(context_parts)

    return context