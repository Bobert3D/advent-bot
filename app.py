import logging
import os
from dotenv import load_dotenv
from slack_bolt import App
from slack_bolt.adapter.socket_mode import SocketModeHandler

load_dotenv()

logging.basicConfig(level=logging.WARNING)

# Initializes your app with your bot token and socket mode handler
app = App(token=os.environ.get("SLACK_BOT_TOKEN"))

WELCOME_CHANNEL_ID = "C0123456789"


@app.event("app_mention")
def handle_mention(event, say):
    say(f"Hiya, <@{event['user']}>, what ya need?!")


@app.event("member_joined_channel")
def welcome_newcomer(event, client, say):
    user_id = event['user']
    channel_id = event['channel']

    if channel_id != WELCOME_CHANNEL_ID:
        return

    user_info = client.users_info(user=user_id)
    if user_info["user"].get("is_bot"):
        return

    say(
        channel=channel_id,
        text=f"Welcome to <#{channel_id}>, <@{user_id}>! :rawr: Happy to have you!"
    )

    client.chat_postMessage(
        channel=user_id,
        text=(
            f"Hiya <@{user_id}>! :wave:\n"
            "Welcome to the crowd! Here are some tips!\n"
            "First say hi! And introduce yourself!!\n"
            "And if you ever need any help just use the command '/idk-newbie' anytime! TY! :ty: "
        )
    )


@app.command("/help-newbie")
def handle_help_command(ack, respond, command):
    ack()
    topic = command.get("text", "").strip().lower()
    user_id = command["user_id"]

    if topic == "channels":
        respond(
            f"Hey <@{user_id}>! Check out the help area first or ask in the channel!"
        )
    else:
        respond(
            f"Hi <@{user_id}>! What ya need?!:\n"
            # "• Type `/help-newbie channels` for recommended channels\n"
            "• Tag `@idk` in any channel with a question!"
        )


@app.message("hello")
def message_hello(message, say):
    say(f"Hey there <@{message['user']}>!")


if __name__ == "__main__":
    SocketModeHandler(app, os.environ["SLACK_APP_TOKEN"]).start()
