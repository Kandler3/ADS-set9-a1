import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

def plot_metrics(csv_filename='results.csv'):
    if not os.path.exists(csv_filename):
        print(f"Файл {csv_filename} не найден!")
        return

    df = pd.read_csv(csv_filename)
    
    sns.set_theme(style="whitegrid")
    
    datasets = df['DataType'].unique()
    
    for dataset in datasets:
        subset = df[df['DataType'] == dataset]
        
        fig, axes = plt.subplots(1, 2, figsize=(16, 6))
        fig.suptitle(f'Сравнение алгоритмов: {dataset}', fontsize=16)

        sns.lineplot(
            data=subset, 
            x='Size', 
            y='Time_us', 
            hue='Algorithm', 
            marker='o', 
            ax=axes[0]
        )
        axes[0].set_title('Время работы $T(N)$')
        axes[0].set_ylabel('Время (мкс)')
        axes[0].set_xlabel('Размер массива (N)')

        sns.lineplot(
            data=subset, 
            x='Size', 
            y='Comparisons', 
            hue='Algorithm', 
            marker='o', 
            ax=axes[1]
        )
        axes[1].set_title('Посимвольные сравнения $C(N)$')
        axes[1].set_ylabel('Количество сравнений')
        axes[1].set_xlabel('Размер массива (N)')

        plt.tight_layout()

        filename = f'plot_{dataset.lower()}.png'
        plt.savefig(filename, dpi=300)
        print(f"График сохранен: {filename}")

if __name__ == '__main__':
    plot_metrics()