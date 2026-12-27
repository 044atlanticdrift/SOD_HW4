from io import BytesIO

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import pandas as pd

import config


def make_chart(data: pd.DataFrame, selected: str) -> BytesIO:
    if selected == "all":
        view = data
        series_keys = [key for key in config.FILTER_OPTIONS if key != "all"]
    else:
        view = data[data[config.FILTER_COLUMN] == selected]
        series_keys = [selected]

    if view.empty:
        raise ValueError("Для выбранного фильтра нет строк")

    aggregated = (
        view.groupby(
            [config.X_COLUMN, config.FILTER_COLUMN],
            as_index=False,
            sort=True,
        )[config.Y_COLUMN]
        .agg(config.AGGREGATION)
    )

    fig, ax = plt.subplots(figsize=(10, 5), dpi=140)

    if config.CHART_TYPE == "line":
        for key in series_keys:
            group = aggregated[aggregated[config.FILTER_COLUMN] == key]
            if not group.empty:
                ax.plot(
                    group[config.X_COLUMN],
                    group[config.Y_COLUMN],
                    marker="o",
                    linewidth=2,
                    label=config.FILTER_OPTIONS[key],
                )
        if selected == "all":
            ax.legend(frameon=False)

    else:
        plot_data = aggregated.copy()
        if config.X_IS_DATE:
            plot_data[config.X_COLUMN] = plot_data[config.X_COLUMN].dt.strftime("%Y-%m-%d")

        if selected == "all":
            pivot = plot_data.pivot(
                index=config.X_COLUMN,
                columns=config.FILTER_COLUMN,
                values=config.Y_COLUMN,
            )
            pivot = pivot.reindex(columns=series_keys)
            pivot = pivot.rename(columns=config.FILTER_OPTIONS)
            pivot.plot(kind="bar", ax=ax, width=0.8)
            ax.legend(frameon=False)
        else:
            ax.bar(
                plot_data[config.X_COLUMN],
                plot_data[config.Y_COLUMN],
                color="#247ba0",
            )

    selected_label = config.FILTER_OPTIONS[selected]
    ax.set_title(f"{config.Y_LABEL}: {selected_label}", loc="left", fontweight="bold")
    ax.set_xlabel(config.X_LABEL)
    ax.set_ylabel(config.Y_LABEL)
    ax.grid(axis="y", color="#d6d6d6", alpha=0.8)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.tick_params(axis="x", rotation=30)
    fig.tight_layout()

    output = BytesIO()
    fig.savefig(output, format="png", bbox_inches="tight")
    plt.close(fig)
    output.seek(0)
    return output
