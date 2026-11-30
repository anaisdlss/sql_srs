import io
import os
import random
from datetime import datetime, timedelta

import duckdb
import pandas as pd

# réinitialiser la base de données
DB_PATH = "data/exercices_sql_tables.duckdb"

# avant de tout effacer, on garde les dates de révision déjà enregistrées
# (exercise_name -> last_reviewed) pour les remettre dans la nouvelle base
saved_dates = {}
if os.path.exists(DB_PATH):
    old_con = duckdb.connect(DB_PATH, read_only=True)
    try:
        saved_dates = dict(
            old_con.execute(
                "SELECT exercise_name, last_reviewed FROM memory_state"
            ).fetchall()
        )
    except duckdb.Error:
        pass  # ancienne base sans table memory_state : rien à garder
    old_con.close()
    os.remove(DB_PATH)

# le dossier data/ est dans .gitignore : il n'existe pas sur Streamlit Cloud,
# il faut le créer sinon DuckDB ne peut pas créer le fichier de la base
os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)

con = duckdb.connect(
    database="data/exercices_sql_tables.duckdb",
)


# ------------------------------------------------------------
# EXERCISES LIST
# la solution de chaque exercice est dans answers/<exercise_name>.sql
# ------------------------------------------------------------
data = {
    "theme": [
        # cross_joins
        "cross_joins",
        "cross_joins",
        "cross_joins",
        # inner_joins
        "inner_joins",
        "inner_joins",
        "inner_joins",
        "inner_joins",
        # left_joins
        "left_joins",
        "left_joins",
        "left_joins",
        # full_outer_joins
        "full_outer_joins",
        "full_outer_joins",
        "full_outer_joins",
        # self_joins
        "self_joins",
        "self_joins",
        "self_joins",
        # case_when
        "case_when",
        "case_when",
        "case_when",
        "case_when",
        # groupby
        "groupby",
        "groupby",
        "groupby",
        "groupby",
        "groupby",
        "groupby",
        # grouping_sets
        "grouping_sets",
        "grouping_sets",
        "grouping_sets",
        "grouping_sets",
        "grouping_sets",
        "grouping_sets",
        "grouping_sets",
        "grouping_sets",
        "grouping_sets",
        "grouping_sets",
        "grouping_sets",
        # window_functions
        "window_functions",
        "window_functions",
        "window_functions",
        "window_functions",
        "window_functions",
        "window_functions",
        "window_functions",
        "window_functions",
        "window_functions",
        "window_functions",
        "window_functions",
        "window_functions",
        "window_functions",
        "window_functions",
        "window_functions",
        "window_functions",
    ],
    "exercise_name": [
        # cross_joins
        "beverages_and_food",
        "sizes_and_trademarks",
        "hours_and_quarters",
        # inner_joins
        "inner_orders_with_details",
        "inner_customers_with_orders",
        "inner_orders_with_products",
        "cross_join_with_inner_join",
        # left_joins
        "left_orders_with_details",
        "left_customers_with_orders",
        "left_orders_with_products",
        # full_outer_joins
        "fo_customers_with_stores",
        "fo_stores_with_products",
        "fo_full_outer_products",
        # self_joins
        "employees_and_managers",
        "orders_following_day",
        "meetings_with_benjamin",
        # case_when
        "wage_raises",
        "revenue_after_discount_cte",
        "revenue_case_when_in_sum",
        "salary_range_avg_count",
        # groupby
        "mean_price_per_neighborhood",
        "neighborhood_coalesce",
        "mean_basket_per_client",
        "clients_above_mean_basket",
        "clients_above_mean_total_sales",
        "meetings_avg_duration_per_colleague",
        # grouping_sets
        "redbull_pct_ctes",
        "sales_grouping_sets",
        "population_grouping_sets",
        "idf_share_filter",
        "refunds_by_contract",
        "refunds_by_contract_and_act",
        "refunds_union",
        "refunds_grouping_sets",
        "refunds_rollup",
        "refunds_cube",
        "refunds_rollup_all",
        # window_functions
        "total_visitors",
        "total_visitors_over",
        "running_total_visitors",
        "running_avg_visitors",
        "moving_avg_daily_sales",
        "moving_avg_7_days",
        "mean_wage_per_department",
        "max_wage_per_department",
        "avg_same_weekday_last_7",
        "lag_visitors",
        "pct_evolution_visitors",
        "row_number_by_sex",
        "row_number_by_department",
        "dense_rank_by_sex",
        "avg_visitors_by_door_weekday",
        "ranking_doors",
    ],
    "tables": [
        # cross_joins
        ["beverages", "food_items"],
        ["sizes", "trademarks"],
        ["hours", "quarters"],
        # inner_joins
        ["df_orders", "df_order_details"],
        ["df_customers", "detailed_order"],
        ["order_client", "df_products"],
        ["beverages_id", "food_items_id"],
        # left_joins
        ["df_orders", "df_order_details"],
        ["df_customers", "detailed_order"],
        ["order_client_left", "df_products"],
        # full_outer_joins
        ["fo_customers", "fo_stores"],
        ["fo_customer_stores", "fo_store_products"],
        ["fo_stores_and_products", "fo_products"],
        # self_joins
        ["df_employees"],
        ["df_sales"],
        ["meetings"],
        # case_when
        ["wages"],
        ["orders_discount"],
        ["orders_discount"],
        ["wages_ranges"],
        # groupby
        ["ventes_immo"],
        ["ventes_immo"],
        ["ventes"],
        ["ventes"],
        ["ventes"],
        ["meetings"],
        # grouping_sets
        ["store_sales"],
        ["store_sales"],
        ["population"],
        ["population"],
        ["health_refunds"],
        ["health_refunds"],
        ["health_refunds"],
        ["health_refunds"],
        ["health_refunds"],
        ["health_refunds"],
        ["health_refunds"],
        # window_functions
        ["capteurs"],
        ["capteurs"],
        ["capteurs"],
        ["capteurs"],
        ["daily_sales"],
        ["capteurs"],
        ["wages"],
        ["wages"],
        ["capteurs"],
        ["capteurs"],
        ["capteurs"],
        ["wages_ranking"],
        ["wages_ranking"],
        ["wages_ranking"],
        ["capteurs_two_doors"],
        ["capteurs_two_doors"],
    ],
    "question": [
        # cross_joins
        (
            "Un café propose des boissons (beverages) et des aliments (food_items). Il "
            "veut créer des formules boisson + aliment. Listez toutes les formules "
            "possibles."
        ),
        (
            "Une boutique vend des vêtements de plusieurs marques (trademarks), chacun "
            "disponible dans plusieurs tailles (sizes). Listez toutes les combinaisons "
            "possibles de marque et de taille."
        ),
        (
            "Un magasin veut une ligne par créneau d'un quart d'heure, entre 8h et 12h."
            " La table hours contient les heures, la table quarters les minutes (0, 15,"
            " 30, 45). Listez tous les créneaux."
        ),
        # inner_joins
        (
            "Une boutique en ligne stocke ses commandes (df_orders : quel client a "
            "passé quelle commande) et leur détail (df_order_details : produit et "
            "quantité de chaque commande). Affichez chaque commande avec son détail."
        ),
        (
            "La table detailed_order contient les commandes avec leur détail, et "
            "df_customers la liste des clients. Affichez les clients qui ont passé "
            "commande, avec le détail de leurs commandes."
        ),
        (
            "La table order_client contient les commandes des clients, et df_products "
            "le catalogue des produits (nom et prix). Affichez les commandes avec les "
            "informations du produit commandé, seulement quand ce produit existe dans "
            "le catalogue."
        ),
        (
            "Un café propose des boissons (beverages_id) et des aliments "
            "(food_items_id). Les deux tables ont une colonne id qui vaut 1 sur toutes "
            "les lignes. En vous servant de cette colonne id, listez toutes les "
            "associations boisson + aliment."
        ),
        # left_joins
        (
            "Une boutique en ligne stocke ses commandes (df_orders) et leur détail "
            "(df_order_details : produit et quantité). Affichez toutes les commandes "
            "avec leur détail, sans perdre aucune commande."
        ),
        (
            "La table df_customers contient tous les clients, et detailed_order les "
            "commandes avec leur détail. Certains clients n'ont jamais commandé. "
            "Affichez tous les clients avec le détail de leurs commandes, y compris "
            "ceux qui n'ont rien commandé."
        ),
        (
            "La table order_client_left contient les clients et leurs commandes, et "
            "df_products le catalogue des produits. Un produit commandé n'existe pas "
            "dans le catalogue. Affichez les commandes avec les informations du "
            "produit, en gardant aussi les lignes dont le produit est inconnu."
        ),
        # full_outer_joins
        (
            "Des clients (fo_customers) possèdent des magasins (fo_stores). Un client "
            "n'a pas de magasin. Affichez tous les clients avec leur magasin, y compris"
            " celui qui n'en a pas."
        ),
        (
            "La table fo_customer_stores contient les clients et leur magasin, et "
            "fo_store_products les produits vendus dans chaque magasin. Affichez les "
            "clients, leurs magasins et les produits vendus, en gardant les clients "
            "sans magasin."
        ),
        (
            "La table fo_stores_and_products contient les clients, leurs magasins et "
            "les produits vendus, et fo_products le catalogue des produits. Certains "
            "produits vendus ne sont pas au catalogue, et certains produits du "
            "catalogue ne sont vendus nulle part. Rassemblez les deux tables en gardant"
            " toutes ces lignes."
        ),
        # self_joins
        (
            "La table df_employees liste les employés d'une entreprise. La colonne "
            "manager_id contient l'employee_id du manager de chaque employé (vide pour "
            "la directrice). Affichez chaque employé avec le nom de son manager, y "
            "compris la directrice."
        ),
        (
            "La table df_sales contient les commandes d'un magasin : le client, le "
            "numéro de commande et le jour (date, de 1 à 30). Retrouvez les clients "
            "venus deux jours de suite, avec leur commande du premier jour et celle du "
            "lendemain."
        ),
        (
            "La table meetings indique qui a participé à chaque réunion (une ligne par "
            "participant) et la durée de la réunion. Pour chaque réunion de Benjamin, "
            "listez les collègues présents avec lui et la durée de la réunion."
        ),
        # case_when
        (
            "La table wages contient le salaire et le département de chaque salarié. La"
            " direction accorde une augmentation de 10 % au département SALES, 5 % à HR"
            " et 3 % à IT, et rien aux autres. Calculez le nouveau salaire de chaque "
            "salarié."
        ),
        (
            "La table orders_discount contient des commandes : quantité, prix unitaire "
            "et code promo éventuel. Le code DISCOUNT10 donne 10 % de réduction et "
            "DISCOUNT20 en donne 20 % ; les autres codes ne donnent rien. Calculez le "
            "chiffre d'affaires après réduction pour chaque code promo."
        ),
        (
            "La table orders_discount contient des commandes : quantité, prix unitaire "
            "et code promo éventuel. Le code DISCOUNT10 donne 10 % de réduction et "
            "DISCOUNT20 en donne 20 % ; les autres codes ne donnent rien. Calculez le "
            "chiffre d'affaires total après réduction, toutes commandes confondues."
        ),
        (
            "La table wages_ranges contient le salaire et le département de chaque "
            "salarié. On classe les salaires en trois tranches : Low (jusqu'à 50000), "
            "Medium (moins de 90000) et High (le reste). Pour chaque département et "
            "chaque tranche, donnez le salaire moyen et le nombre de salariés."
        ),
        # groupby
        (
            "La table ventes_immo contient des ventes d'appartements à Lille : le "
            "quartier et le prix. Le quartier est parfois inconnu. Quel est le prix de "
            "vente moyen dans chaque quartier ?"
        ),
        (
            "La table ventes_immo contient des ventes d'appartements à Lille : le "
            "quartier et le prix. Le quartier est parfois inconnu. Calculez le prix "
            "moyen par quartier, en regroupant les ventes sans quartier sous le nom "
            "'inconnu'."
        ),
        (
            "La table ventes contient les achats des clients d'un magasin (un achat par"
            " ligne). Quel est le panier moyen (montant moyen d'un achat) de chaque "
            "client ?"
        ),
        (
            "La table ventes contient les achats des clients d'un magasin (un achat par"
            " ligne). Quels clients ont un panier moyen supérieur au montant moyen de "
            "l'ensemble des achats ?"
        ),
        (
            "La table ventes contient les achats des clients d'un magasin (un achat par"
            " ligne). Calculez ce que chaque client a dépensé au total, puis gardez "
            "ceux qui ont dépensé plus que la moyenne de ces totaux."
        ),
        (
            "La table meetings indique qui a participé à chaque réunion (une ligne par "
            "participant) et la durée de la réunion. Benjamin veut savoir avec qui il "
            "passe ses réunions les plus longues. Calculez la durée moyenne de ses "
            "réunions avec chacun de ses collègues."
        ),
        # grouping_sets
        (
            "La table store_sales contient les ventes de trois magasins, par produit. "
            "Le directeur veut savoir quelle place prend le redbull. Pour chaque "
            "magasin, donnez les ventes de redbull, les ventes totales et la part du "
            "redbull dans les ventes."
        ),
        (
            "La table store_sales contient les ventes de trois magasins, par produit. "
            "Dans un seul tableau, donnez les ventes de chaque produit dans chaque "
            "magasin, ainsi qu'une ligne de total par magasin (avec 'tous_produits' "
            "comme nom de produit)."
        ),
        (
            "La table population contient la population de trois régions (IDF, HDF, "
            "PACA) de 2016 à 2020. Dans un seul tableau, donnez la population de chaque"
            " région chaque année, ainsi qu'une ligne de total par année (avec 'pays' "
            "comme région)."
        ),
        (
            "La table population contient la population de trois régions (IDF, HDF, "
            "PACA) de 2016 à 2020. Pour chaque année, donnez la population de l'IDF, la"
            " population totale des trois régions et la part de l'IDF dans ce total."
        ),
        (
            "La table health_refunds contient 1000 remboursements d'une mutuelle santé "
            ": type de contrat, type d'acte, âge, sexe, année et montant remboursé. "
            "Quel est le montant total remboursé pour chaque type de contrat ?"
        ),
        (
            "La table health_refunds contient 1000 remboursements d'une mutuelle santé "
            ": type de contrat, type d'acte, âge, sexe, année et montant remboursé. "
            "Quel est le montant total remboursé pour chaque combinaison de type de "
            "contrat et de type d'acte ?"
        ),
        (
            "La table health_refunds contient 1000 remboursements d'une mutuelle santé."
            " Dans une seule colonne typologie, listez le montant total remboursé pour "
            "chaque type de contrat, puis pour chaque type d'acte, les uns sous les "
            "autres."
        ),
        (
            "La table health_refunds contient 1000 remboursements d'une mutuelle santé."
            " Dans un seul tableau, donnez le montant total remboursé par type de "
            "contrat et, séparément, par type d'acte, chacun dans sa propre colonne."
        ),
        (
            "La table health_refunds contient 1000 remboursements d'une mutuelle santé."
            " Donnez le montant total remboursé par type de contrat et type d'acte, "
            "puis le sous-total de chaque type de contrat, et enfin le total général."
        ),
        (
            "La table health_refunds contient 1000 remboursements d'une mutuelle santé."
            " Donnez le montant total remboursé pour toutes les combinaisons possibles "
            ": par contrat et acte, par contrat seul, par acte seul, et le total "
            "général."
        ),
        (
            "La table health_refunds contient 1000 remboursements d'une mutuelle santé."
            " Donnez le montant total remboursé avec tous les sous-totaux, du niveau le"
            " plus détaillé (contrat, acte, tranche d'âge, sexe, année) en remontant "
            "niveau par niveau jusqu'au total général."
        ),
        # window_functions
        (
            "La table capteurs contient le nombre de visiteurs comptés chaque jour à "
            "l'entrée d'un magasin (porte_a), en août 2023. Combien de visiteurs sont "
            "venus au total sur la période ?"
        ),
        (
            "La table capteurs contient le nombre de visiteurs comptés chaque jour à "
            "l'entrée d'un magasin. Gardez toutes les lignes, et ajoutez sur chacune le"
            " nombre total de visiteurs de la période."
        ),
        (
            "La table capteurs contient le nombre de visiteurs comptés chaque jour à "
            "l'entrée d'un magasin. Ajoutez sur chaque ligne le nombre de visiteurs "
            "cumulé depuis le premier jour jusqu'à ce jour."
        ),
        (
            "La table capteurs contient le nombre de visiteurs comptés chaque jour à "
            "l'entrée d'un magasin. Ajoutez sur chaque ligne la moyenne des visiteurs "
            "depuis le premier jour jusqu'à ce jour."
        ),
        (
            "La table daily_sales contient les ventes d'un magasin pour chaque jour de "
            "septembre 2023. Pour lisser les variations, calculez pour chaque jour la "
            "moyenne des ventes sur 5 jours : les 2 jours d'avant, le jour lui-même et "
            "les 2 jours d'après."
        ),
        (
            "La table capteurs contient le nombre de visiteurs comptés chaque jour à "
            "l'entrée d'un magasin. Ajoutez sur chaque ligne la moyenne des visiteurs "
            "sur les 7 derniers jours d'ouverture, ce jour compris."
        ),
        (
            "La table wages contient le salaire et le département de chaque salarié. "
            "Gardez tous les salariés, et ajoutez sur chaque ligne le salaire moyen de "
            "son département."
        ),
        (
            "La table wages contient le salaire et le département de chaque salarié. "
            "Ajoutez sur chaque ligne le salaire le plus élevé du département, et une "
            "colonne qui indique si le salarié touche ce salaire maximum."
        ),
        (
            "La table capteurs contient le nombre de visiteurs comptés chaque jour à "
            "l'entrée d'un magasin (weekday : 2 = mardi ... 7 = samedi). La "
            "fréquentation dépend du jour de la semaine. Pour chaque jour, calculez la "
            "moyenne des visiteurs sur les 7 derniers jours de la même journée de la "
            "semaine (ce jour compris), puis un seuil d'alerte égal à 80 % de cette "
            "moyenne."
        ),
        (
            "La table capteurs contient le nombre de visiteurs comptés chaque jour à "
            "l'entrée d'un magasin (weekday : 2 = mardi ... 7 = samedi). Pour comparer "
            "chaque jour au même jour de la semaine précédente, ajoutez sur chaque "
            "ligne le nombre de visiteurs de ce jour-là (par exemple, pour un samedi, "
            "celui du samedi d'avant)."
        ),
        (
            "La table capteurs contient le nombre de visiteurs comptés chaque jour à "
            "l'entrée d'un magasin (weekday : 2 = mardi ... 7 = samedi). Pour chaque "
            "jour, ajoutez le nombre de visiteurs du même jour de la semaine "
            "précédente, puis l'évolution : (visiteurs du jour - visiteurs de la "
            "semaine précédente) / visiteurs de la semaine précédente."
        ),
        (
            "La table wages_ranking contient le salaire, le département et le sexe de "
            "chaque salarié. Numérotez les salariés de chaque sexe de 1 à n, du salaire"
            " le plus élevé au plus bas, sans ex aequo : à salaire égal, par ordre "
            "alphabétique du nom."
        ),
        (
            "La table wages_ranking contient le salaire, le département et le sexe de "
            "chaque salarié. Numérotez les salariés de chaque département de 1 à n, du "
            "salaire le plus élevé au plus bas, sans ex aequo : à salaire égal, par "
            "ordre alphabétique du nom."
        ),
        (
            "La table wages_ranking contient le salaire, le département et le sexe de "
            "chaque salarié. Plusieurs salariés gagnent la même chose. Classez les "
            "salariés de chaque sexe du salaire le plus élevé au plus bas : deux "
            "salaires égaux ont la même place, et la place suivante ne saute pas de "
            "numéro (1, 2, 2, 3...)."
        ),
        (
            "La table capteurs_two_doors contient le nombre de visiteurs comptés chaque"
            " jour aux deux entrées d'un magasin (porte_a et porte_b). Pour chaque "
            "porte et chaque jour de la semaine, ajoutez la moyenne des visiteurs "
            "depuis la première date jusqu'à la date de la ligne."
        ),
        (
            "La table capteurs_two_doors contient le nombre de visiteurs comptés chaque"
            " jour aux deux entrées d'un magasin (porte_a et porte_b). Calculez "
            "d'abord, pour chaque porte et chaque jour de la semaine, la moyenne des "
            "visiteurs depuis la première date jusqu'à la date de la ligne. Puis, "
            "chaque jour, classez les deux portes selon cette moyenne (la plus "
            "fréquentée en 1)."
        ),
    ],
    "last_reviewed": ["1970-01-01"] * 53,
}
memory_state_df = pd.DataFrame(data)

# remettre les dates des exercices déjà révisés (les nouveaux restent en 1970)
memory_state_df["last_reviewed"] = [
    saved_dates.get(name, date)
    for name, date in zip(
        memory_state_df["exercise_name"], memory_state_df["last_reviewed"]
    )
]
con.execute("CREATE TABLE IF NOT EXISTS memory_state AS SELECT * FROM memory_state_df")


# ----------------------
#  CROSS JOIN
# ----------------------


CSV = """
beverage,price
orange juice,2.5
Expresso,2
Tea,3
"""
beverages = pd.read_csv(io.StringIO(CSV))

con.execute("CREATE TABLE IF NOT EXISTS beverages AS SELECT * FROM beverages")

CSV2 = """
food_item,food_price
cookie juice,2.5
chocolatine,2
muffin,3
"""
food_items = pd.read_csv(io.StringIO(CSV2))

con.execute("CREATE TABLE IF NOT EXISTS food_items AS SELECT * FROM food_items")

sizes = """
size
XS
M
L
XL
"""
sizes = pd.read_csv(io.StringIO(sizes))
con.execute("CREATE TABLE IF NOT EXISTS sizes AS SELECT * FROM sizes")

trademarks = """
trademark
Nike
Asphalte
Abercrombie
Lewis
"""

trademarks = pd.read_csv(io.StringIO(trademarks))
con.execute("CREATE TABLE IF NOT EXISTS trademarks AS SELECT * FROM trademarks")

hours = """
hour
8
9
10
11
12
"""
hours = pd.read_csv(io.StringIO(hours))
con.execute("CREATE TABLE IF NOT EXISTS hours AS SELECT * FROM hours")

quarters = """
quarter
0
15
30
45
"""
quarters = pd.read_csv(io.StringIO(quarters))
con.execute("CREATE TABLE IF NOT EXISTS quarters AS SELECT * FROM quarters")


# ----------------------
#  INNER JOIN & LEFT JOIN
# ----------------------

df_orders = """
order_id,customer_id
1,101
2,102
3,103
4,104
5,105
"""
df_orders = pd.read_csv(io.StringIO(df_orders))
con.execute("CREATE TABLE IF NOT EXISTS df_orders AS SELECT * FROM df_orders")

df_customers = """
customer_id,customer_name
101,Toufik
102,Daniel
103,Tancrède
104,Kaouter
105,Jean-Nicolas
106,David
"""
df_customers = pd.read_csv(io.StringIO(df_customers))
con.execute("CREATE TABLE IF NOT EXISTS df_customers AS SELECT * FROM df_customers")

df_products = """
product_id,product_name,product_price
101,Laptop,800
103,Ipad,400
104,Livre,30
105,Petitos,2
"""
df_products = pd.read_csv(io.StringIO(df_products))
con.execute("CREATE TABLE IF NOT EXISTS df_products AS SELECT * FROM df_products")

df_order_details = """
order_id,product_id,quantity
1,102,2
2,104,1
3,101,3
4,103,2
5,105,1
"""
df_order_details = pd.read_csv(io.StringIO(df_order_details))
con.execute(
    "CREATE TABLE IF NOT EXISTS df_order_details AS SELECT * FROM df_order_details"
)

# tables intermédiaires (résultats des exercices précédents)
con.execute("""
CREATE TABLE IF NOT EXISTS detailed_order AS
SELECT * FROM df_orders
INNER JOIN df_order_details USING (order_id)
""")
con.execute("""
CREATE TABLE IF NOT EXISTS order_client AS
SELECT * FROM df_customers
INNER JOIN detailed_order USING (customer_id)
""")
con.execute("""
CREATE TABLE IF NOT EXISTS order_client_left AS
SELECT * FROM df_customers
LEFT JOIN detailed_order USING (customer_id)
""")

# cross join avec un inner join : une colonne id qui vaut 1 partout
beverages_id = """
beverage,price,id
orange juice,2.5,1
Expresso,2,1
Tea,3,1
"""
beverages_id = pd.read_csv(io.StringIO(beverages_id))
con.execute("CREATE TABLE IF NOT EXISTS beverages_id AS SELECT * FROM beverages_id")

food_items_id = """
food_item,food_price,id
cookie,2.5,1
chocolatine,2,1
muffin,3,1
"""
food_items_id = pd.read_csv(io.StringIO(food_items_id))
con.execute("CREATE TABLE IF NOT EXISTS food_items_id AS SELECT * FROM food_items_id")


# ----------------------
#  FULL OUTER JOIN
# ----------------------

fo_customers = """
customer_id,customer_name
11,Zeinaba
12,Tancrède
13,Israel
14,Kaouter
15,Alan
"""
fo_customers = pd.read_csv(io.StringIO(fo_customers))
con.execute("CREATE TABLE IF NOT EXISTS fo_customers AS SELECT * FROM fo_customers")

fo_stores = """
store_id,customer_id
1,11
2,12
3,13
4,15
"""
fo_stores = pd.read_csv(io.StringIO(fo_stores))
con.execute("CREATE TABLE IF NOT EXISTS fo_stores AS SELECT * FROM fo_stores")

fo_store_products = """
store_id,product_id
1,101
1,103
1,105
2,101
2,103
3,104
4,105
"""
fo_store_products = pd.read_csv(io.StringIO(fo_store_products))
con.execute(
    "CREATE TABLE IF NOT EXISTS fo_store_products AS SELECT * FROM fo_store_products"
)

fo_products = """
product_id,product_name,product_price
100,Cherry coke,3
101,Laptop,800
103,Ipad,400
104,Livre,30
"""
fo_products = pd.read_csv(io.StringIO(fo_products))
con.execute("CREATE TABLE IF NOT EXISTS fo_products AS SELECT * FROM fo_products")

# tables intermédiaires
con.execute("""
CREATE TABLE IF NOT EXISTS fo_customer_stores AS
SELECT * FROM fo_customers
LEFT JOIN fo_stores USING (customer_id)
""")
con.execute("""
CREATE TABLE IF NOT EXISTS fo_stores_and_products AS
SELECT * FROM fo_customer_stores
LEFT JOIN fo_store_products USING (store_id)
""")


# ----------------------
#  SELF JOIN
# ----------------------

df_employees = """
employee_id,employee_name,manager_id
11,Sophie,13
12,Sylvie,
13,Daniel,12
14,Kaouter,13
15,David,11
"""
df_employees = pd.read_csv(io.StringIO(df_employees))
con.execute("CREATE TABLE IF NOT EXISTS df_employees AS SELECT * FROM df_employees")

# ventes : 88 commandes réparties sur 30 jours
random.seed(42)
df_sales = pd.DataFrame(
    {
        "order_id": list(range(1110, 1198)),
        "customer_id": random.choices([11, 12, 13, 14, 15, 11, 12, 13, 14], k=88),
    }
)
df_sales["date"] = [d // 3 + 1 for d in range(1, 89)]
con.execute("CREATE TABLE IF NOT EXISTS df_sales AS SELECT * FROM df_sales")

# réunions : qui était à quelle réunion, et combien de temps elle a duré
random.seed(42)
person_names = ["Benjamin", "Florian", "Tarik", "Bob", "Sirine", "Alice"]
meetings_data = []
for meeting_id in range(150):
    for person_name in random.sample(person_names, random.randint(1, 5)):
        meetings_data.append((meeting_id, person_name))
meetings_df = pd.DataFrame(meetings_data, columns=["meeting_id", "person_name"])

meetings_with_florian = set(
    meetings_df.loc[meetings_df["person_name"] == "Florian", "meeting_id"]
)
durations = []
for meeting_id in meetings_df["meeting_id"].unique():
    duration = random.randint(10, 60)
    if meeting_id in meetings_with_florian:
        duration += random.randint(50, 55)  # les réunions avec Florian durent plus
    durations.append((meeting_id, duration))
durations_df = pd.DataFrame(durations, columns=["meeting_id", "duration_minutes"])

meetings = meetings_df.merge(durations_df, on="meeting_id")
con.execute("CREATE TABLE IF NOT EXISTS meetings AS SELECT * FROM meetings")


# ----------------------
#  CASE WHEN
# ----------------------

wages = """
name,wage,department
Toufik,60000,IT
Jean-Nicolas,75000,HR
Daniel,55000,SALES
Kaouter,80000,IT
Sylvie,70000,IT
Sebastien,90000,HR
Diane,65000,SALES
Romain,72000,IT
François,68000,HR
Anna,85000,SALES
Zeinaba,100000,IT
Gregory,120000,IT
Karima,95000,HR
Arthur,83000,SALES
Benjamin,110000,CEO
"""
wages = pd.read_csv(io.StringIO(wages))
con.execute("CREATE TABLE IF NOT EXISTS wages AS SELECT * FROM wages")

# même table, mais Jean-Nicolas gagne 35000 (pour avoir un salaire "Low")
wages_ranges = wages.copy()
wages_ranges.loc[wages_ranges["name"] == "Jean-Nicolas", "wage"] = 35000
con.execute("CREATE TABLE IF NOT EXISTS wages_ranges AS SELECT * FROM wages_ranges")

orders_discount = """
order_id,product_id,quantity,price_per_unit,discount_code
1,101,5,10.0,
2,102,3,25.0,DISCOUNT10
3,101,2,10.0,DISCOUNT20
4,103,4,8.0,
5,102,6,25.0,
6,103,2,8.0,UNKNOWN
"""
orders_discount = pd.read_csv(io.StringIO(orders_discount))
con.execute(
    "CREATE TABLE IF NOT EXISTS orders_discount AS SELECT * FROM orders_discount"
)


# ----------------------
#  GROUP BY
# ----------------------

ventes_immo = """
flat_id,neighborhood,price
0,vieux_lille,460000
1,vieux_lille,430000
2,vieux_lille,450000
3,,470000
4,vieux_lille,440000
10,gambetta,336000
11,,333000
12,gambetta,335000
13,gambetta,337000
14,gambetta,334000
20,centre,356000
21,centre,353000
22,,355000
23,centre,357000
24,centre,354000
30,wazemmes,260000
31,,230000
32,wazemmes,250000
33,wazemmes,270000
34,wazemmes,240000
"""
ventes_immo = pd.read_csv(io.StringIO(ventes_immo))
con.execute("CREATE TABLE IF NOT EXISTS ventes_immo AS SELECT * FROM ventes_immo")

clients = ["Oussama", "Julie", "Chris", "Tom", "Jean-Nicolas"]
clients += ["Aline", "Ben", "Toufik", "Sylvie", "David"]
montants = [110, 49, 65, 23, 24, 3.99, 29, 48.77, 44, 10, 60, 12, 62, 19, 75] * 2
ventes = pd.DataFrame({"montant": montants, "client": clients * 3})
con.execute("CREATE TABLE IF NOT EXISTS ventes AS SELECT * FROM ventes")


# ----------------------
#  GROUPING SETS, FILTER, ROLLUP & CUBE
# ----------------------

store_sales = """
store_id,product_name,amount
Armentieres,redbull,45
Armentieres,chips,60
Armentieres,wine,60
Armentieres,redbull,45
Lille,redbull,100
Lille,chips,140
Lille,wine,190
Lille,icecream,170
Douai,redbull,55
Douai,chips,70
Douai,wine,20
Douai,icecream,45
"""
store_sales = pd.read_csv(io.StringIO(store_sales))
con.execute("CREATE TABLE IF NOT EXISTS store_sales AS SELECT * FROM store_sales")

population = """
year,region,population
2016,IDF,1010000
2017,IDF,1020000
2018,IDF,1030000
2019,IDF,1040000
2020,IDF,1000000
2016,HDF,910000
2017,HDF,920000
2018,HDF,930000
2019,HDF,940000
2020,HDF,900000
2016,PACA,810000
2017,PACA,820000
2018,PACA,830000
2019,PACA,840000
2020,PACA,950000
"""
population = pd.read_csv(io.StringIO(population))
con.execute("CREATE TABLE IF NOT EXISTS population AS SELECT * FROM population")

# remboursements santé : 1000 actes générés aléatoirement
random.seed(42)
contrats = ["senior", "jeunes", "expat", "famille", "salarié"]
cout_moyen_par_acte = {
    "pharmacie": 15,
    "consultation_generaliste": 25,
    "hospitalisation": 2800,
    "biologie": 150,
    "radio": 1300,
    "maternite": 1700,
}
refunds = []
for _ in range(1000):
    sexe = random.choice(["homme", "femme"])
    actes_possibles = list(cout_moyen_par_acte)
    if sexe == "homme":
        actes_possibles.remove("maternite")
    acte = random.choice(actes_possibles)
    cout_moyen = cout_moyen_par_acte[acte]
    refunds.append(
        {
            "type_contrat": random.choice(contrats),
            "sexe": sexe,
            "type_acte": acte,
            "groupe_age": random.choice(["18-25", "25-45", "45-65", "65+"]),
            "annee": random.choice([2017, 2018, 2019]),
            # montant entier : pas de différences d'arrondi dans les sommes
            "montant_rembourse": max(
                1, round(random.gauss(cout_moyen, cout_moyen / 3.5))
            ),
        }
    )
health_refunds = pd.DataFrame(refunds)
con.execute("CREATE TABLE IF NOT EXISTS health_refunds AS SELECT * FROM health_refunds")


# ----------------------
#  WINDOW FUNCTIONS
# ----------------------

capteurs = """
date,capteur_id,visiteurs_count,weekday
2023-08-01,porte_a,4200,3
2023-08-02,porte_a,5300,4
2023-08-03,porte_a,4400,5
2023-08-04,porte_a,5500,6
2023-08-05,porte_a,6000,7
2023-08-07,porte_a,4200,2
2023-08-08,porte_a,4700,3
2023-08-09,porte_a,5300,4
2023-08-10,porte_a,4400,5
2023-08-11,porte_a,5500,6
2023-08-12,porte_a,6000,7
2023-08-14,porte_a,3900,2
2023-08-15,porte_a,4200,3
2023-08-16,porte_a,4700,4
2023-08-17,porte_a,3600,5
2023-08-18,porte_a,5000,6
2023-08-19,porte_a,5500,7
2023-08-21,porte_a,4300,2
2023-08-22,porte_a,4900,3
2023-08-23,porte_a,5500,4
2023-08-24,porte_a,4700,5
2023-08-25,porte_a,5800,6
2023-08-26,porte_a,6000,7
2023-08-28,porte_a,4300,2
2023-08-29,porte_a,4750,3
2023-08-30,porte_a,5500,4
2023-08-31,porte_a,4700,5
2023-09-01,porte_a,5600,6
2023-09-02,porte_a,4000,7
2023-09-04,porte_a,4500,2
"""
capteurs = pd.read_csv(io.StringIO(capteurs), parse_dates=["date"])
con.execute("CREATE TABLE IF NOT EXISTS capteurs AS SELECT * FROM capteurs")

# deuxième porte : mêmes jours, fréquentation entre 50 % et 150 % de la porte A
random.seed(42)
porte_b = capteurs.copy()
porte_b["capteur_id"] = "porte_b"
porte_b["visiteurs_count"] = [
    round(x * (random.random() + 0.5)) for x in porte_b["visiteurs_count"]
]
capteurs_two_doors = pd.concat([capteurs, porte_b])
con.execute(
    "CREATE TABLE IF NOT EXISTS capteurs_two_doors AS SELECT * FROM capteurs_two_doors"
)

# ventes quotidiennes de septembre 2023
random.seed(42)
start_date = datetime(2023, 9, 1)
daily_sales = pd.DataFrame(
    {
        "date": [start_date + timedelta(days=x) for x in range(30)],
        "daily_sales": [random.randint(1, 7) * 1000 for _ in range(30)],
    }
)
con.execute("CREATE TABLE IF NOT EXISTS daily_sales AS SELECT * FROM daily_sales")

# salaires avec le sexe et des salaires ex aequo (pour ROW_NUMBER / RANK)
wages_ranking = """
name,wage,department,sex
Toufik,60000,IT,H
Jean-Nicolas,75000,HR,H
Daniel,55000,SALES,H
Kaouter,100000,IT,F
Sylvie,70000,IT,F
Sebastien,90000,HR,H
Diane,65000,SALES,F
Romain,100000,IT,H
François,68000,HR,H
Anna,85000,SALES,F
Zeinaba,100000,IT,F
Gregory,120000,IT,H
Karima,95000,HR,F
Arthur,83000,SALES,H
Benjamin,110000,CEO,H
"""
wages_ranking = pd.read_csv(io.StringIO(wages_ranking))
con.execute("CREATE TABLE IF NOT EXISTS wages_ranking AS SELECT * FROM wages_ranking")

con.close()
