from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data' / 'dados_sinteticos.csv'
OUT = ROOT / 'outputs'
OUT.mkdir(exist_ok=True)


def main():
    df = pd.read_csv(DATA, parse_dates=['mes']).sort_values('mes')
    if df.empty or df[['mes', 'obitos']].isna().any().any():
        raise ValueError('A base precisa conter datas e contagens válidas.')
    if (df['obitos'] < 0).any():
        raise ValueError('A contagem de óbitos não pode ser negativa.')

    df['indice'] = np.arange(len(df), dtype=float)
    treino, teste = df.iloc[:-6], df.iloc[-6:]
    coef = np.polyfit(treino['indice'], treino['obitos'], 1)
    teste_pred = np.maximum(0, np.polyval(coef, teste['indice']))
    mae = float(np.mean(np.abs(teste['obitos'].to_numpy() - teste_pred)))

    futuro_idx = np.arange(len(df), len(df) + 3, dtype=float)
    futuro_datas = pd.date_range(df['mes'].max() + pd.offsets.MonthBegin(1), periods=3, freq='MS')
    previsao = np.maximum(0, np.polyval(coef, futuro_idx))
    resultado = pd.DataFrame({'mes': futuro_datas, 'obitos_estimados': np.rint(previsao).astype(int)})
    resultado.to_csv(OUT / 'previsao_obitos.csv', index=False)

    plt.figure(figsize=(10, 5))
    plt.plot(df['mes'], df['obitos'], marker='o', label='Histórico sintético')
    plt.plot(resultado['mes'], resultado['obitos_estimados'], marker='o', linestyle='--', label='Projeção linear')
    plt.title('Série sintética e projeção exploratória')
    plt.xlabel('Mês'); plt.ylabel('Contagem fictícia'); plt.legend(); plt.grid(alpha=.25)
    plt.tight_layout(); plt.savefig(OUT / 'tendencia_obitos.png', dpi=150); plt.close()
    print(f'MAE exploratório no período de teste (6 meses): {mae:.2f}')
    print(resultado.to_string(index=False))


if __name__ == '__main__':
    main()
