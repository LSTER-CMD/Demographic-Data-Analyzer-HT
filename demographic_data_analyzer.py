import pandas as pd


def calculate_demographic_data(print_data=True):
    # Lee los datos del archivo
    # El nombre del archivo para este proyecto de freeCodeCamp es 'adult.data.csv'
    df = pd.read_csv('adult.data.csv')

    # ¿Cuántas personas de cada raza están representadas en este conjunto de datos? 
    # Esto debería ser una serie de Pandas con los nombres de las razas como etiquetas de índice.
    race_count = df['race'].value_counts()

    # ¿Cuál es la edad promedio de los hombres?
    average_age_men = round(df[df['sex'] == 'Male']['age'].mean(), 1)

    # ¿Cuál es el porcentaje de personas que tienen un título de Bachelor?
    total_people = len(df)
    bachelors_count = len(df[df['education'] == 'Bachelors'])
    percentage_bachelors = round((bachelors_count / total_people) * 100, 1)

    # ¿Qué porcentaje de personas con educación avanzada (`Bachelors`, `Masters`, o `Doctorate`) ganan más de 50K?
    # ¿Qué porcentaje de personas sin educación avanzada ganan más de 50K?

    # con y sin `Bachelors`, `Masters`, o `Doctorate`
    higher_education_list = ['Bachelors', 'Masters', 'Doctorate']
    
    higher_education = df[df['education'].isin(higher_education_list)]
    lower_education = df[~df['education'].isin(higher_education_list)]

    # porcentaje con salario >50K
    higher_education_rich_count = len(higher_education[higher_education['salary'] == '>50K'])
    higher_education_rich = round((higher_education_rich_count / len(higher_education)) * 100, 1)
    
    lower_education_rich_count = len(lower_education[lower_education['salary'] == '>50K'])
    lower_education_rich = round((lower_education_rich_count / len(lower_education)) * 100, 1)

    # ¿Cuál es el número mínimo de horas que una persona trabaja por semana (característica 'hours-per-week')?
    min_work_hours = df['hours-per-week'].min()

    # ¿Qué porcentaje de las personas que trabajan el número mínimo de horas por semana tienen un salario de >50K?
    num_min_workers_df = df[df['hours-per-week'] == min_work_hours]
    num_min_workers = len(num_min_workers_df)

    rich_min_workers_count = len(num_min_workers_df[num_min_workers_df['salary'] == '>50K'])
    
    rich_percentage = 0
    if num_min_workers > 0:
        rich_percentage = round((rich_min_workers_count / num_min_workers) * 100, 1)

    # ¿Qué país tiene el mayor porcentaje de personas que ganan >50K?
    country_counts = df['native-country'].value_counts()
    rich_country_counts = df[df['salary'] == '>50K']['native-country'].value_counts()

    # Calculamos el porcentaje de ricos para cada país
    # Usamos .fillna(0) por si un país tiene 0 personas ricas (evitar NaN)
    percentage_rich_by_country = (rich_country_counts / country_counts * 100).fillna(0)

    highest_earning_country = percentage_rich_by_country.idxmax()
    highest_earning_country_percentage = round(percentage_rich_by_country.max(), 1)

    # Identificar la ocupación más popular para aquellos que ganan >50K en India.
    india_rich_df = df[(df['native-country'] == 'India') & (df['salary'] == '>50K')]
    
    # Obtenemos la ocupación más común (el índice 0 de value_counts())
    # O usamos idxmax() que devuelve el índice con el valor máximo
    top_IN_occupation = india_rich_df['occupation'].value_counts().idxmax()

    # NO MODIFICAR DEBAJO DE ESTA LÍNEA

    if print_data:
        print("Number of each race:\n", race_count) 
        print("Average age of men:", average_age_men)
        print(f"Percentage with Bachelors degrees: {percentage_bachelors}%")
        print(f"Percentage with higher education that earn >50K: {higher_education_rich}%")
        print(f"Percentage without higher education that earn >50K: {lower_education_rich}%")
        print(f"Min work time: {min_work_hours} hours/week")
        print(f"Percentage of rich among those who work fewest hours: {rich_percentage}%")
        print("Country with highest percentage of rich:", highest_earning_country)
        print(f"Highest percentage of rich people in country: {highest_earning_country_percentage}%")
        print("Top occupations in India:", top_IN_occupation)

    return {
        'race_count': race_count,
        'average_age_men': average_age_men,
        'percentage_bachelors': percentage_bachelors,
        'higher_education_rich': higher_education_rich,
        'lower_education_rich': lower_education_rich,
        'min_work_hours': min_work_hours,
        'rich_percentage': rich_percentage,
        'highest_earning_country': highest_earning_country,
        'highest_earning_country_percentage':
        highest_earning_country_percentage,
        'top_IN_occupation': top_IN_occupation
    }
