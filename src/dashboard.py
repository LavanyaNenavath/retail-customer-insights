"""Build an original dashboard preview from the cleaned data."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, PercentFormatter
import pandas as pd
from analysis import DATA, REPORTS, clean_data, metrics

def main():
    d = clean_data(pd.read_csv(DATA / "customer_shopping_behavior.csv"))
    k = metrics(d)
    ink, muted, teal, bg = "#152C3F", "#64748B", "#087E8B", "#F0F5F7"
    fig = plt.figure(figsize=(13, 8), facecolor=bg)
    fig.text(.055, .94, "Retail Customer Insights", fontsize=27, weight="bold", color=ink)
    fig.text(.055, .90, "Shopping behavior • purchase records, USD | Portfolio adaptation: Lavanya", fontsize=12, color=muted)
    tiles = [("Recorded revenue", f"${k['revenue_usd']:,}"),
             ("Purchase records", f"{k['purchase_records']:,}"),
             ("Average purchase", f"${k['avg_purchase_usd']:.2f}"),
             ("Subscription rate", f"{k['subscriber_rate_pct']:.1f}%")]
    for i, (label, val) in enumerate(tiles):
        ax=fig.add_axes([.055+i*.229, .755, .213, .105])
        ax.set_facecolor("white")
        ax.set_xticks([]); ax.set_yticks([])
        for spine in ax.spines.values(): spine.set_visible(False)
        ax.text(.065,.69,label,transform=ax.transAxes,fontsize=11,color=muted)
        ax.text(.065,.19,val,transform=ax.transAxes,fontsize=21,weight="bold",color=ink)
    axes=[fig.add_axes([x,y,.395,.235]) for y in [.43,.115] for x in [.10,.57]]
    def polish(ax,title):
        ax.set_facecolor(bg)
        ax.set_title(title,loc="left",fontsize=13,weight="bold",color=ink,pad=10)
        for side in ["top","right","left","bottom"]: ax.spines[side].set_visible(False)
        ax.grid(axis='x',color="#DCE6EA",linewidth=.7)
        ax.set_axisbelow(True)
        ax.tick_params(axis="both",labelsize=10,length=0,colors=ink)
    ax=axes[0]
    cat=d.groupby("category").purchase_amount.sum().sort_values()
    bars=ax.barh(cat.index,cat.values,color=teal,height=.58)
    ax.bar_label(bars,labels=[f'${x/1000:.1f}k' for x in cat],padding=5,fontsize=9,color=ink)
    ax.set_xlim(0,cat.max()*1.28); ax.xaxis.set_major_formatter(FuncFormatter(lambda x,p:f"${x/1000:.0f}k"))
    polish(ax,"Revenue by product category")
    ax=axes[1]
    season=d.groupby("season").purchase_amount.sum().reindex(["Spring","Summer","Fall","Winter"])
    bars=ax.bar(season.index,season.values,color=["#91B8BE","#91B8BE","#087E8B","#91B8BE"],width=.58)
    ax.bar_label(bars,labels=[f'${x/1000:.1f}k' for x in season],padding=5,fontsize=9,color=ink)
    ax.set_ylim(0,season.max()*1.22); ax.yaxis.set_major_formatter(FuncFormatter(lambda x,p:f"${x/1000:.0f}k"))
    polish(ax,"Recorded revenue by season"); ax.grid(False,axis="x"); ax.grid(axis="y",color="#DCE6EA")
    ax=axes[2]
    history=d.groupby("history_segment").subscriber_flag.mean().reindex(["0–5 prior","6–20 prior","21+ prior"])*100
    bars=ax.barh(history.index,history.values,color="#326B8B",height=.54)
    ax.bar_label(bars,labels=[f"{x:.1f}%" for x in history],padding=6,fontsize=10,color=ink)
    ax.set_xlim(0,36); ax.xaxis.set_major_formatter(PercentFormatter(100))
    polish(ax,"Subscription rate by purchase history")
    ax=axes[3]
    s=d.loc[d.rating_imputed.eq(0)].groupby("shipping_type").review_rating.mean().sort_values()
    bars=ax.barh(s.index,s.values,color="#326B8B",height=.55)
    ax.bar_label(bars,labels=[f"{x:.2f}" for x in s],padding=5,fontsize=9,color=ink)
    ax.set_xlim(0,5); polish(ax,"Observed review rating by shipping type")
    fig.text(.055,.035,"One record per customer in this dataset. Review averages exclude 37 imputed ratings. No transaction dates or margins.",color=muted,fontsize=10)
    REPORTS.mkdir(exist_ok=True)
    fig.savefig(REPORTS/"dashboard.png",dpi=170,facecolor=bg)
    plt.close(fig)

if __name__ == "__main__":
    main()
