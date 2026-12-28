# Patching dependencies

I patched `notifications.send_email` to test the welcome message without sending email. The test checks the returned text and verifies the recipient and subject with `assert_called_once_with`.

In the weather example I used `@patch` to supply 20 and 5 for the two branches. In the report example I supplied 2030 and checked the name `Report-2030`.

Run `python3 -m pytest -v` from this folder.
