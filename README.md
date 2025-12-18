# RASA VH Assistant
Local desktop NLP solution for the [Virtual Human Toolkit](https://vhtoolkit.ict.usc.edu). This repo mainly contains configuration files. For the integration code with the VHToolkit, see https://github.com/USC-ICT/vhtoolkit. 

# Documentation 

See the dedicated [VHToolkit documentation](https://github.com/USC-ICT/vhtoolkit/wiki/Set-Up-Local-AI-Service:-Rasa-(NLP)).

# Useful Rasa Commands
<ul>
  <li>Run Project using the latest trained model: <b>rasa run --enable-api --cors "*" --port 8080</b></li>
  <li>Run Project using model of your choice: <b>rasa run --model models/MODEL_NAME.tar.gz --enable-api --cors "*" --port 8080</b></li>
  <li>Train a new Rasa model: <b>rasa train</b></li>
  <li>Inspect your latest model: <b>rasa inspect</b></li>
</ul>

