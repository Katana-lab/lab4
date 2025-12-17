from flask import Flask
from controllers.user_controller import user_bp
from controllers.story_controller import story_bp
from controllers.comment_controller import comment_bp
from controllers.tag_controller import tag_bp

app = Flask(__name__)

app.register_blueprint(tag_bp)
app.register_blueprint(user_bp)
app.register_blueprint(story_bp)
app.register_blueprint(comment_bp)

if __name__ == "__main__":
    app.run(debug=True)