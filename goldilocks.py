def goldilocks_zone(koi_steff, koi_srad):
    # Habitable zone calculation based on stellar luminosity
    luminosity = koi_srad**2 * (koi_steff / 5778)**4
    inner = (luminosity / 1.1) ** 0.5
    outer = (luminosity / 0.53) ** 0.5
    return round(inner, 3), round(outer, 3)

def habitability_score(koi_prad, koi_teq, koi_insol, koi_steff, koi_srad):
    score = 0
    reasons = []

    # Planet size (Earth-like = 0.5 to 2.0 Earth radii)
    if 0.5 <= koi_prad <= 2.0:
        score += 30
        reasons.append("Earth-like size")

    # Temperature (habitable = 180K to 310K)
    if 180 <= koi_teq <= 310:
        score += 30
        reasons.append("Temperature in habitable range")

    # Insolation flux (Earth = 1.0, habitable = 0.3 to 1.5)
    if 0.3 <= koi_insol <= 1.5:
        score += 20
        reasons.append("Insolation flux similar to Earth")

    # Star type (Sun-like = 4000K to 7000K)
    if 4000 <= koi_steff <= 7000:
        score += 10
        reasons.append("Sun-like host star")

    # Goldilocks zone
    inner, outer = goldilocks_zone(koi_steff, koi_srad)
    if inner <= 1.0 <= outer:
        score += 10
        reasons.append("Star's habitable zone includes Earth-like orbit")

    return score, reasons, inner, outer