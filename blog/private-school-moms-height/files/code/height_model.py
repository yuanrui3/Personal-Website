"""Numbers behind 'Why Private School Moms in China Look So Tall'.

Three small calculations, all on a bivariate normal model of husband and wife
height. Inputs are published figures; see the article for the sources.

  1. Check the model against Taiwanese school parents (Tao 2016).
  2. How far selection on income can shift mean height.
  3. How often a wife looks as tall as her husband at an affluent school gate.

Run:  python3 height_model.py
"""
import numpy as np
from scipy.stats import norm

R = 0.23  # husband-wife height correlation, Tao (2016)


def p_wife_as_tall(mu_h, mu_w, sd_h, sd_w, r, shoes=0.0, within=0.0):
    """P(wife + shoes >= husband - within). `shoes` is her shoe advantage in cm."""
    sd_gap = np.sqrt(sd_h**2 + sd_w**2 - 2 * r * sd_h * sd_w)
    return norm.cdf((within - (mu_h - mu_w - shoes)) / sd_gap)


def p_given_husband(h, mu_h, mu_w, sd_h, sd_w, r, shoes=0.0):
    """P(wife + shoes >= h) for a husband of height h."""
    mean_w = mu_w + r * sd_w / sd_h * (h - mu_h)
    sd_cond = sd_w * np.sqrt(1 - r**2)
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
    print(f"   share of the random-to-observed drop explained by r alone: "
          f"{(0.0484 - model) / (0.0484 - 0.0238):.0%}")

    print("\n2. Selection on income (women, SD of height 5 cm)")
    for beta in (0.008, 0.009, 0.013):
        for sd_w in (0.5, 0.65, 0.8):
            shifts = [selection_shift(beta, 5.0, sd_w, p) for p in (0.10, 0.05, 0.01)]
            print(f"   premium {100 * beta:.1f}%/cm, SD log wage {sd_w}: "
                  f"top 10% +{shifts[0]:.2f}, top 5% +{shifts[1]:.2f}, top 1% +{shifts[2]:.2f} cm")
    z = norm.ppf(0.95)
    print(f"   correlation needed for +2.5 cm in the top 5%: {2.5 / (5.0 * norm.pdf(z) / 0.05):.2f}")
    print("   men (SD 6 cm, premium 1.1%/cm, SD log wage 0.65), top 5%: "
          f"+{selection_shift(0.011, 6.0, 0.65, 0.05):.2f} cm")

    print("\n3. The school gate: fathers 173 (SD 6), mothers 162 (SD 5), r = 0.23")
    mu_h, mu_w, sd_h, sd_w = 173.0, 162.0, 6.0, 5.0
    nat = p_wife_as_tall(169.7, 158.0, sd_h, sd_w, R)
    print(f"   national means 169.7 / 158.0, barefoot: wife as tall or taller in {100 * nat:.1f}%")
    for shoes in (0, 2, 3):
        a = p_wife_as_tall(mu_h, mu_w, sd_h, sd_w, R, shoes)
        b = p_wife_as_tall(mu_h, mu_w, sd_h, sd_w, R, shoes, within=3)
        print(f"   her shoes +{shoes} cm over his: looks as tall or taller {100 * a:.1f}%, "
              f"within 3 cm or taller {100 * b:.1f}%")
    for h in (166, 168, 173, 179):
        row = [100 * p_given_husband(h, mu_h, mu_w, sd_h, sd_w, R, s) for s in (0, 2, 3)]
        print(f"   father {h} cm: wife looks as tall or taller, shoes +0/+2/+3: "
              f"{row[0]:.1f}% / {row[1]:.1f}% / {row[2]:.1f}%")

    rng = np.random.default_rng(0)
    cov = [[sd_h**2, R * sd_h * sd_w], [R * sd_h * sd_w, sd_w**2]]
    hw = rng.multivariate_normal([mu_h, mu_w], cov, 3_000_000)
    looks = hw[:, 1] + 2 >= hw[:, 0]
    short = hw[:, 0] <= 168
    print(f"   fathers of 168 cm or less: {short.mean():.0%} of all fathers, "
          f"{short[looks].mean():.0%} of couples where she looks as tall (shoes +2)")
    print(f"   share of those short fathers whose wife looks as tall: {looks[short].mean():.0%}")
    print(f"   mean barefoot height in those couples: husband {hw[looks, 0].mean():.1f}, "
          f"wife {hw[looks, 1].mean():.1f}")


if __name__ == "__main__":
    main()
