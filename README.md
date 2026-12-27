# HR-Intelligence-Assistant
AI-powered HR Intelligence Assistant

### Retrieval Limitations

The current retrieval system uses vector similarity search to find the top 3 matching chunks for a query.

During testing, the system returned relevant results for the sick leave query. However, the dress code query returned unrelated information about working hours and emergency leave.

This happens because vector search returns the closest matches even when none of them directly answer the question.

A similarity score alone is not enough to determine whether a result is relevant. For example, the maternity leave query scored 0.786, while the unrelated dress code query scored 0.769.

The next step is to evaluate the retrieved content before generating an answer, so the system can avoid providing unsupported information.
