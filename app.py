import os
import random
import re
import subprocess
import sys
from datetime import date, timedelta

import duckdb
import pandas as pd
import streamlit as st

DB_PATH = "data/exercices_sql_tables.duckdb"


@st.cache_resource
def get_connection() -> duckdb.DuckDBPyConnection:
    """
    Open the local database once for the whole app.

    The database is created with init_db.py only if it does not exist yet:
    the review dates saved in memory_state are kept between launches.
    """
    if not os.path.exists(DB_PATH):
        subprocess.run([sys.executable, "init_db.py"], check=True)
    return duckdb.connect(DB_PATH, read_only=False)


# la connexion est partagée par tous les visiteurs : une connexion DuckDB
# refuse deux requêtes en même temps ("connection is busy"), donc chaque
# exécution du script utilise son propre curseur
con = get_connection().cursor()


# commandes SQL à repérer dans les solutions, pour donner un indice
SQL_COMMANDS = [
    "CROSS JOIN",
    "INNER JOIN",
    "LEFT JOIN",
    "FULL OUTER JOIN",
    "USING",
    "WHERE",
    "GROUP BY",
    "GROUPING SETS",
    "ROLLUP",
    "CUBE",
    "HAVING",
    "UNION",
    "CASE WHEN",
    "COALESCE",
    "FILTER",
    "SUM",
    "AVG",
    "COUNT",
    "MAX",
    "OVER",
    "PARTITION BY",
    "ORDER BY",
    "ROWS BETWEEN",
    "LAG",
    "ROW_NUMBER",
    "DENSE_RANK",
]


def find_sql_commands(solution: str) -> list[str]:
    """
    List the SQL commands used in the solution query (used as a hint).

    Args:
        solution (str): SQL query of the solution.

    Returns:
        list[str]: commands found, in the order of SQL_COMMANDS.
        "WITH (CTE)" is added first when the query starts with a CTE.
    """
    query = " ".join(solution.upper().split())  # une seule ligne, en majuscules
    commands = [c for c in SQL_COMMANDS if re.search(rf"\b{c}\b", query)]
    if query.startswith("WITH "):
        commands.insert(0, "WITH (CTE)")
    return commands


def check_query_solution(solution_df: pd.DataFrame, query: str) -> None:
    """
    Run the user's SQL query and compare its result with the expected solution.

    Steps:
        1. Execute the query on the database and display the result.
        2. Reorder the result's columns like the solution's
           (a KeyError means some columns are missing).
        3. Sort the rows of both DataFrames so row order does not matter,
           then compare them cell by cell and display the differences.
        4. Warn if the number of rows differs from the solution.

    Args:
        solution_df (pd.DataFrame): expected result of the exercise.
        query (str): SQL query written by the user.

    Returns:
        None: feedback is displayed directly in the Streamlit app.
    """
    result = con.execute(query).df()
    st.dataframe(result)

    try:
        result = result[solution_df.columns]  # dans meme ordre
        cols = list(solution_df.columns)
        result_sorted = result.sort_values(cols).reset_index(drop=True)
        solution_sorted = solution_df.sort_values(cols).reset_index(drop=True)
        differences = result_sorted.compare(solution_sorted)
        if differences.empty:
            st.success("Bonne réponse !")
        else:
            st.dataframe(differences)
    except KeyError:
        st.warning("Some columns are missing")

    n_lines_differences = result.shape[0] - solution_df.shape[0]
    if n_lines_differences != 0:
        st.write(f"Result has {n_lines_differences} lines with the solution")


def select_theme_and_exercices() -> pd.DataFrame:
    """
    Let the user pick a theme and return the matching exercises.

    Steps:
        1. Fetch the available themes from the memory_state table.
        2. Display a selectbox so the user can choose a theme.
        3. Fetch the exercises of that theme, sorted from the least
           recently reviewed to the most recent, and display them.

    Returns:
        pd.DataFrame: exercises of the selected theme, sorted by
        last_reviewed, with an index reset from 0 (row 0 is the
        exercise to review first). Empty if no theme is selected.
    """
    available_theme = (
        con.execute("SELECT DISTINCT theme FROM memory_state ORDER BY theme")
        .df()["theme"]
        .tolist()
    )
    available_theme.append("all")

    theme = st.selectbox(
        "What would you like to review?",
        available_theme,
        index=None,
        placeholder="Select a theme",
    )
    if theme == "all":
        exercice = con.execute("SELECT * FROM memory_state").df()
    else:
        exercice = con.execute(
            "SELECT * FROM memory_state WHERE theme = ?", [theme]
        ).df()

    # graine aléatoire mémorisée : le tirage ne change pas à chaque rerun
    if "seed" not in st.session_state:
        st.session_state["seed"] = random.randint(0, 1_000_000)

    # mélange, puis tri stable par date : parmi les exercices qui ont
    # la même date, l'ordre reste aléatoire
    exercice = (
        exercice.sample(frac=1, random_state=st.session_state["seed"])
        .sort_values("last_reviewed", kind="stable")
        .reset_index(drop=True)
    )
    st.dataframe(exercice)
    return exercice


# zone de saisie SQL en police "code" (à chasse fixe), comme un éditeur
st.markdown(
    """
    <style>
    textarea {
        font-family: "Source Code Pro", Menlo, Consolas, monospace !important;
        font-size: 14px !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.header("""
SQL SRS
Spaced Repetition System with SQL
""")

try:

    with st.sidebar:
        exercices = select_theme_and_exercices()

    exercice_name = exercices.loc[0, "exercise_name"]
    solution_fichier = f"answers/{exercice_name}.sql"

    with open(solution_fichier, "r") as f:
        solution = f.read()

    solution_df = con.execute(solution).df()

    st.subheader("Exercice")
    st.info(exercices.loc[0, "question"])

    # bouton pour afficher les noms de colonnes attendus (ceux de la solution)
    # on mémorise le clic pour que les colonnes restent affichées
    # pendant qu'on écrit sa requête, jusqu'au changement d'exercice
    if st.button("Voir les colonnes attendues"):
        st.session_state["colonnes_affichees"] = exercice_name
    if st.session_state.get("colonnes_affichees") == exercice_name:
        st.write("Colonnes attendues : " + ", ".join(solution_df.columns))

    # bouton pour afficher les commandes SQL utilisées dans la solution
    if st.button("Voir un indice"):
        st.session_state["indice_affiche"] = exercice_name
    if st.session_state.get("indice_affiche") == exercice_name:
        commandes = find_sql_commands(solution)
        st.write("Commandes à utiliser : " + ", ".join(f"`{c}`" for c in commandes))

    tab2, tab3 = st.tabs(["Table", "Solution query"])

    with tab2:
        tables_exercice = exercices.loc[0, "tables"]
        for table in tables_exercice:
            st.write(f"table: {table}")
            table_df = con.execute(f"SELECT * FROM {table}").df()
            st.dataframe(table_df)

    with tab3:
        # st.code affiche le texte tel quel (st.write transformait >= en ≥)
        st.code(solution, language="sql")

    st.subheader("Entrez votre code :")

    with st.form("Query"):
        query = st.text_area(label="Votre requête SQL ici", key="user_input")
        submitted = st.form_submit_button("Valider")

    if query:
        check_query_solution(solution_df, query)

    def review_later(n_jours: int, exercice_name: str) -> None:
        next_date = date.today() + timedelta(days=n_jours)
        con.execute(
            "UPDATE memory_state SET last_reviewed = ? WHERE exercise_name = ?",
            [next_date, exercice_name],
        )
        st.session_state["user_input"] = ""  # vide la zone de texte
        st.session_state["seed"] = random.randint(0, 1_000_000)  # nouveau tirage

    cols = st.columns(4)

    for col, n_jours in zip(cols[:3], [2, 7, 21]):
        with col:
            st.button(
                f"Revoir dans {n_jours} jours",
                on_click=review_later,
                args=(n_jours, exercice_name),
            )

except KeyError:
    st.write("Veuillez sélectionner un thème")
