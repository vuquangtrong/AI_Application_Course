# Efficient Azure OpenAI API Usage with Function Calling, Batching, and Robust Retry Mechanisms

Run:

``` bash
python3 process_customer_inquiries.sh
```

## Sample inputs and outputs

``` txt
2025-11-09 16:16:44,462 - INFO - Customer Support Email Drafting Batch Processing Started
2025-11-09 16:16:44,462 - INFO - Starting batch processing for 3 prompts
2025-11-09 16:16:44,462 - INFO - Processing prompt 1/3
2025-11-09 16:16:44,462 - INFO - Processing inquiry: I've been charged twice for my subscription this m...
2025-11-09 16:16:48,519 - INFO - HTTP Request: POST https://aiportalapi.stu-platform.live/jpe/chat/completions "HTTP/1.1 200 OK"
2025-11-09 16:16:48,537 - INFO - Received response with finish_reason: tool_calls
2025-11-09 16:16:48,537 - INFO - Function called: analyze_sentiment
2025-11-09 16:16:48,537 - INFO - Executing analyze_sentiment: sentiment=negative, urgency=high, issue_category=billing
2025-11-09 16:16:48,537 - INFO - Function called: draft_email
2025-11-09 16:16:48,537 - INFO - Executing draft_email: subject=Urgent: Double Billing Issue - Immediate Resolutio, body=Dear Valued Customer,

Thank you for bringing this, resolution=Process an immediate investigation and refund the
2025-11-09 16:16:48,538 - INFO - Prompt 1 processed successfully
2025-11-09 16:16:49,538 - INFO - Processing prompt 2/3
2025-11-09 16:16:49,538 - INFO - Processing inquiry: Your product keeps crashing when I try to upload l...
2025-11-09 16:16:53,602 - INFO - HTTP Request: POST https://aiportalapi.stu-platform.live/jpe/chat/completions "HTTP/1.1 200 OK"
2025-11-09 16:16:53,604 - INFO - Received response with finish_reason: tool_calls
2025-11-09 16:16:53,604 - INFO - Function called: analyze_sentiment
2025-11-09 16:16:53,604 - INFO - Executing analyze_sentiment: sentiment=negative, urgency=high, issue_category=technical
2025-11-09 16:16:53,604 - INFO - Function called: draft_email
2025-11-09 16:16:53,604 - INFO - Executing draft_email: subject=Technical Support: File Upload Crash Issue - Troub, body=Dear Valued Customer,

Thank you for contacting us, resolution=Provide comprehensive troubleshooting guidance and
2025-11-09 16:16:53,605 - INFO - Prompt 2 processed successfully
2025-11-09 16:16:54,605 - INFO - Processing prompt 3/3
2025-11-09 16:16:54,605 - INFO - Processing inquiry: I'm very satisfied with your service and would lik...
2025-11-09 16:16:57,286 - INFO - HTTP Request: POST https://aiportalapi.stu-platform.live/jpe/chat/completions "HTTP/1.1 200 OK"
2025-11-09 16:16:57,287 - INFO - Received response with finish_reason: stop
2025-11-09 16:16:57,287 - INFO - No function calls triggered, returning text response
2025-11-09 16:16:57,287 - INFO - Prompt 3 processed successfully
2025-11-09 16:16:58,288 - INFO - Batch processing complete. Successful: 3, Failed: 0
2025-11-09 16:16:58,288 - INFO -
--- Batch Processing Results ---
2025-11-09 16:16:58,288 - INFO - Total Inquiries: 3
2025-11-09 16:16:58,288 - INFO - Successful: 3
2025-11-09 16:16:58,288 - INFO - Failed: 0
2025-11-09 16:16:58,288 - INFO -
--- Response 1 ---
2025-11-09 16:16:58,289 - INFO - Inquiry: I've been charged twice for my subscription this m...
2025-11-09 16:16:58,289 - INFO - Function calls made: 2
2025-11-09 16:16:58,289 - INFO -   - Function: analyze_sentiment
2025-11-09 16:16:58,289 - INFO -     Arguments: {
      "sentiment": "negative",
      "urgency": "high",
      "issue_category": "billing"
}
2025-11-09 16:16:58,289 - INFO -   - Function: draft_email
2025-11-09 16:16:58,289 - INFO -     Arguments: {
      "subject": "Urgent: Double Billing Issue - Immediate Resolution",
      "body": "Dear Valued Customer,\n\nThank you for bringing this billing issue to our attention. We sincerely apologize for the inconvenience caused by the duplicate charge on your subscription this month.\n\nWe understand how frustrating this situation is, and we're committed to resolving it immediately. Our billing team has been notified of your case and will:\n\n1. Investigate the duplicate charge on your account right away\n2. Verify the exact amounts and dates of both charges\n3. Process a refund for the duplicate charge promptly\n4. Review your account to prevent similar issues in the future\n\nTo expedite the resolution, we will need to review your account details. You can expect to hear back from our specialized billing team within 24 hours with a specific resolution and timeline for the refund.",
      "resolution": "Process an immediate investigation and refund the duplicate charge to your original payment method within 1-2 business days, with a follow-up review of the account to prevent future billing errors."
}
2025-11-09 16:16:58,289 - INFO -
--- Response 2 ---
2025-11-09 16:16:58,289 - INFO - Inquiry: Your product keeps crashing when I try to upload l...
2025-11-09 16:16:58,289 - INFO - Function calls made: 2
2025-11-09 16:16:58,290 - INFO -   - Function: analyze_sentiment
2025-11-09 16:16:58,290 - INFO -     Arguments: {
      "sentiment": "negative",
      "urgency": "high",
      "issue_category": "technical"
}
2025-11-09 16:16:58,290 - INFO -   - Function: draft_email
2025-11-09 16:16:58,290 - INFO -     Arguments: {
      "subject": "Technical Support: File Upload Crash Issue - Troubleshooting Steps",
      "body": "Dear Valued Customer,\n\nThank you for contacting us, and I sincerely apologize for the frustration you're experiencing with file uploads crashing our product. We take this issue seriously and are here to help you resolve it.\n\nTo better assist you, I'd like to gather some information and provide troubleshooting steps:\n\n**Information Needed:**\n- What is the approximate size of the files you're trying to upload?\n- What file format(s) are you uploading?\n- What operating system and browser are you using?\n- Are there any error messages displayed when the crash occurs?\n\n**Initial Troubleshooting Steps:**\n1. Clear your browser cache and cookies, then try again\n2. Try uploading from a different browser to isolate the issue\n3. Ensure your internet connection is stable\n4. Check that your application is updated to the latest version\n5. Try uploading a smaller file to determine if size is the limiting factor\n\n**Next Steps:**\nPlease provide the information above, and if the troubleshooting steps don't resolve the issue, we can escalate this to our technical team for further investigation. We're committed to getting this fixed for you as quickly as possible.",
      "resolution": "Provide comprehensive troubleshooting guidance and escalation to technical team if needed to resolve the file upload crash issue"
}
2025-11-09 16:16:58,290 - INFO -
--- Response 3 ---
2025-11-09 16:16:58,290 - INFO - Inquiry: I'm very satisfied with your service and would lik...
2025-11-09 16:16:58,290 - INFO - Response: I appreciate your positive feedback! However, I should clarify that I'm here to help analyze and respond to customer support inquiries, not to directly manage account upgrades.

To help you find the best upgrade options, here are the steps I'd recommend:

1. **Log into your account** - Most upgrade options are available in your account settings or dashboard
2. **Contact our sales team** - They can provide personalized recommendations based on your current plan and needs
3. **Check our pricing page** - You can review all available plans and their features

Since you've expressed satisfaction with our service, I'd be happy to draft a professional response if you were asking this as a customer inquiry. Alternatively, if you have a specific question about our services or need support with something else, please let me know and I can assist you further!

Is there anything else I can help you with regarding customer support matters?
```
