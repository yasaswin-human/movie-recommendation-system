🎬 Movie Recommender
A content‑based movie recommendation system built with Streamlit and scikit‑learn.
It suggests similar movies based on the genres and overview of a selected film using TF‑IDF vectorization and cosine similarity.
✨ Features
Select a movie from a dropdown list.

Get top 5 movie recommendations instantly.

Simple, clean, and interactive UI built with Streamlit.

Lightweight and fast for small to medium datasets.

🧠 How It Works
Data Preprocessing (model.py):

Combines genres and overview into a single content column.

Uses TfidfVectorizer (with English stop words removed) to convert text into numerical vectors.

Computes the cosine similarity matrix between all movies.

Recommendation (app.py):

Loads the pre‑computed similarity matrix and movie data.

Finds the index of the selected movie.

Retrieves the top 5 most similar movies (excluding itself).

🛠️ Technologies Used
Python 3.7+

Streamlit – for the interactive web interface

pandas – data manipulation

scikit‑learn – TF‑IDF vectorization and cosine similarity

pickle – model serialization

🚀 Getting Started
1. Clone the repository
bash
git clone https://github.com/yourusername/movie-recommender.git
cd movie-recommender
2. Install dependencies
bash
pip install streamlit pandas scikit-learn
3. Prepare the data and build the model
Make sure movies.csv is in the project folder, then run:

bash
python model.py
This will generate movies.pkl and similarity.pkl.

4. Launch the Streamlit app
bash
streamlit run app.py
A browser window will open with the app ready to use.

📊 Sample Data
The repository includes a movies.csv with 10 movies:

title	genres	overview
Avatar	Action Adventure	A marine on an alien planet
Titanic	Romance Drama	A love story on a sinking ship
...	...	...
You can replace this file with your own dataset (must contain title, genres, and overview columns) – no changes to the code are required.

🤝 Contributing
Contributions, issues, and feature requests are welcome!
Feel free to open an issue or submit a pull request.

📄 License
This project is open source and available under the MIT License.
