# %%
import pandas as pd
import matplotlib.pyplot as plt

print("Projeto ETL Logístico iniciado 🚚")


# %%
dados = {
    'transportadora': ['Alfa', 'Beta', 'Gama', 'Delta', 'Alfa', 'Beta'],
    'cidade': ['Aracaju', 'Recife', 'Salvador', 'Fortaleza', 'Natal', 'Maceió'],
    'tempo_entrega': [5, 8, 4, 7, 6, 9],
    'custo_entrega': [250, 320, 210, 290, 270, 350],
    'status': ['No Prazo', 'Atrasado', 'No Prazo', 'Atrasado', 'No Prazo', 'Atrasado']
}

df = pd.DataFrame(dados)

df

# %%
df.info()

# %%
media_tempo = df['tempo_entrega'].mean()

print("Tempo médio de entrega:", media_tempo)

# %%
media_custo = df['custo_entrega'].mean()

print("Custo médio:", media_custo)

# %%
atrasadas = df[df['status'] == 'Atrasado']

atrasadas

# %%
no_prazo = df[df['status'] == 'No Prazo']

no_prazo


# %%
df.groupby('transportadora')['custo_entrega'].mean()

# %%
df.groupby('transportadora')['tempo_entrega'].mean()

# %%
df.groupby('transportadora')['tempo_entrega'].mean().plot(kind='bar')

plt.title('Tempo Médio de Entrega por Transportadora')
plt.xlabel('Transportadora')
plt.ylabel('Dias')

plt.show()

# %%
df['status'].value_counts().plot(kind='pie', autopct='%1.1f%%')

plt.title('Status das Entregas')

plt.ylabel('')

plt.show()


# %%
df['custo_entrega'].plot(kind='line')

plt.title('Evolução dos Custos de Entrega')
plt.xlabel('Entrega')
plt.ylabel('Custo')

plt.show()

# %%
import os

os.listdir()

# %%
import pandas as pd
import matplotlib.pyplot as plt

# %%
df = pd.read_csv('entregas.csv.csv', encoding='latin1')

df

# %%
df = pd.read_csv('entregas.csv.csv', encoding='latin1', sep=';')

df

# %%
df['cidade'] = df['cidade'].replace('Macei¢', 'Maceió')

df

# %%
df['custo_por_dia'] = df['custo_entrega'] / df['tempo_entrega']

df

# %%
df.groupby('transportadora')['custo_por_dia'].mean()

# %%
df.info()

# %%
df.describe()

# %%
df.isnull().sum()

# %%
df['custo_por_dia'] = df['custo_entrega'] / df['tempo_entrega']

df

# %%
df.groupby('transportadora')['custo_por_dia'].mean()

# %%
df.groupby('transportadora')['custo_por_dia'].mean().plot(kind='bar')

plt.title('Custo Médio por Dia - Transportadoras')
plt.xlabel('Transportadora')
plt.ylabel('Custo por Dia')

plt.show()

# %%
df.to_csv('entregas_tratadas.csv', index=False)

# %%
df.isnull().sum()

# %%
df.dtypes

# %%
df.describe()

# %%
df.groupby('transportadora').agg({
    'tempo_entrega':'mean',
    'custo_entrega':'mean'
}).sort_values('tempo_entrega')

# %%
df.dtypes

# %%
def classificar_entrega(tempo):
    if tempo <= 5:
        return 'Excelente'
    elif tempo <= 7:
        return 'Boa'
    else:
        return 'Ruim'

df['classificacao'] = df['tempo_entrega'].apply(classificar_entrega)

df

# %%
df[['transportadora','tempo_entrega','classificacao']]

# %%
df['classificacao'].value_counts()

# %%
df['classificacao'].value_counts().plot(kind='bar')

plt.title('Classificação das Entregas')
plt.show()

# %%
from sqlalchemy import create_engine

engine = create_engine(
    'postgresql+psycopg2://postgres:SUA_SENHA@localhost:5432/logistica_etl'
)

print("Conectado com sucesso!")

# %%
import psycopg2

print(psycopg2.__version__)

# %%
import psycopg2

try:
    conn = psycopg2.connect(
        host="127.0.0.1",
        database="postgres",
        user="postgres",
        password="280225",
        port="5432"
    )

    print("Conectado com sucesso!")
    
except Exception as e:
    print(type(e))
    print(e)

# %%
from sqlalchemy import create_engine

engine = create_engine(
    "postgresql+psycopg2://postgres:280225@127.0.0.1:5432/logistica_etl"
)

print("Engine criada com sucesso!")

# %%
print(
    "host=", "127.0.0.1",
    "database=", "logistica_etl",
    "user=", "postgres",
    "password=", "280225",
    "port=", "5432"
)

# %%
import sys

print(sys.version)

# %%
import sqlalchemy
print(sqlalchemy.__version__)

# %%
pip show psycopg2

# %%
pip show sqlalchemy

# %%
import sys
print(sys.version)

# %%
import sqlalchemy
print(sqlalchemy.__version__)


