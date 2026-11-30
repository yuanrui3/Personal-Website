"""Numbers behind 'Why Private School Moms in China Look So Tall'.

Three small calculations, all on a bivariate normal model of husband and wife
height. Inputs are published figures; see the article for the sources.

  1. Check the model against Taiwanese school parents (Tao 2016).
  2. How far selection on income can shift mean height.
  3. How often a wife looks as tall as her husband at the school gate,
     with Chengdu parents of the 1970s generation, if nobody prefers anything.

Run:  python3 height_model.py
"""
import numpy as np
from scipy.stats import norm

R = 0.23  # husband-wife height correlation, Tao (2016)

# The school gate: Chengdu adults aged 40-44 measured in 2019 (167.0 / 157.5 cm)
# plus about a centimetre of income selection for each sex.
GATE = dict(mu_h=168.0, mu_w=158.0, sd_h=6.0, sd_w=5.0)
SHOES = 2.0  # her shoes add this much more than his, cm (assumption)


def p_wife_as_tall(mu_h, mu_w, sd_h, sd_w, r=R, shoes=0.0, within=0.0):
    """P(wife + shoes >= husband - within)."""
    sd_gap = np.sqrt(sd_h**2 + sd_w**2 - 2 * r * sd_h * sd_w)
    return norm.cdf((within - (mu_h - mu_w - shoes)) / sd_gap)


def wife_given_husband(h, mu_h, mu_w, sd_h, sd_w, r=R):
    """Mean and SD of the wife's height for a husband of height h."""
    return mu_w + r * sd_w / sd_h * (h - mu_h), sd_w * np.sqrt(1 - r**2)


def p_given_husband(h, mu_h, mu_w, sd_h, sd_w, r=R, shoes=0.0):
    """P(wife + shoes >= h) for a husband of height h."""
    mean_w, sd_cond = wife_given_husband(h, mu_h, mu_w, sd_h, sd_w, r)
    return 1 - norm.cdf((h - shoes - mean_w) / sd_cond)


def selection_shift(beta, sd_height, sd_logwage, top_share):
    """Mean height shift (cm) from keeping the top `top_share` by wage.

    beta is the wage premium per cm (0.009 = 0.9%). The implied height-wage
    correlation is beta * sd_height / sd_logwage; the shift is that correlation
    times sd_height times the selection intensity phi(z) / p.
    """
    rho = beta * sd_height / sd_logwage
    z = norm.ppf(1 - top_share)
    return rho * sd_height * norm.pdf(z) / top_share


def main():
    print("1. Taiwan check: husbands 169.4 (SD 5.36), wives 157.9 (SD 5.03), n = 1,344")
    # Heights are recorded in whole cm, so 'wife taller' means a gap of at most -0.5.
    for r in (0.0, R):
        p = p_wife_as_tall(169.4, 157.9, 5.36, 5.03, r, within=-0.5)
        print(f"   model, r = {r:.2f}: wife taller in {100 * p:.2f}% of couples")
    print("   paper: 4.84% under random pairing, 2.38% observed")
    model = p_wife_as_tall(169.4, 157.9, 5.36, 5.03, R, within=-0.5)
    print(f"   observed / model with r = 0.23: {0.0238 / model:.2f}")

    print("\n2. Selection on income")
    for beta in (0.008, 0.013):
        for sd_w in (0.5, 0.8):
            s5 = selection_shift(beta, 5.0, sd_w, 0.05)
            s1 = selection_shift(beta, 5.0, sd_w, 0.01)
            print(f"   women, premium {100 * beta:.1f}%/cm, SD log wage {sd_w}: "
                  f"top 5% +{s5:.2f} cm, top 1% +{s1:.2f} cm")
    print("   men (SD 6 cm, premium 1.1%/cm, SD log wage 0.65), top 5%: "
          f"+{selection_shift(0.011, 6.0, 0.65, 0.05):.2f} cm")

    g = GATE
    print(f"\n3. The gate: fathers {g['mu_h']:.0f} (SD 6), mothers {g['mu_w']:.0f} (SD 5), r = {R}")
    for label, mh, mw in (("national averages 169.7 / 158.0", 169.7, 158.0),
                          ("Chengdu ages 40-44, 167.0 / 157.5", 167.0, 157.5)):
        p = p_wife_as_tall(mh, mw, 6.0, 5.0)
        print(f"   barefoot, {label}: wife as tall or taller in {100 * p:.1f}%")
    for shoes in (0.0, SHOES, 3.0):
        a = p_wife_as_tall(**g, shoes=shoes)
        b = p_wife_as_tall(**g, shoes=shoes, within=3)
        print(f"   her shoes +{shoes:.0f} cm over his: looks as tall or taller {100 * a:.1f}%, "
              f"within 3 cm or taller {100 * b:.1f}%")
    for h in (160, 162, 165, 168, 174):
        mean_w, _ = wife_given_husband(h, **g)
        p = p_given_husband(h, **g, shoes=SHOES)
        print(f"   father {h} cm: wife averages {mean_w:.1f} cm barefoot; "
              f"looks as tall or taller in shoes {100 * p:.1f}%")

    rng = np.random.default_rng(0)
    cov = [[g["sd_h"]**2, R * g["sd_h"] * g["sd_w"]],
           [R * g["sd_h"] * g["sd_w"], g["sd_w"]**2]]
    hw = rng.multivariate_normal([g["mu_h"], g["mu_w"]], cov, 3_000_000)
    looks = hw[:, 1] + SHOES >= hw[:, 0]
    short = hw[:, 0] <= g["mu_h"] - g["sd_h"]
    print(f"   fathers of {g['mu_h'] - g['sd_h']:.0f} cm or less: {short.mean():.0%} of fathers, "
          f"{short[looks].mean():.0%} of couples where she looks as tall")
    print(f"   share of those short fathers whose wife looks as tall: {looks[short].mean():.0%}")
    print(f"   mean barefoot height in couples where she looks as tall: "
          f"husband {hw[looks, 0].mean():.1f}, wife {hw[looks, 1].mean():.1f}")
    print(f"   mothers of 165 cm or more: {100 * (1 - norm.cdf((165 - g['mu_w']) / g['sd_w'])):.0f}%")


if __name__ == "__main__":
    main()
