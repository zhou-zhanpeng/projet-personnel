# Exécuter dans le dossier décompressé (R de base, aucun paquet).
d <- read.csv("data/raw/covid19-wastewater.csv", stringsAsFactors = FALSE)
d <- subset(d, Location == "Montreal North" &
              measureid == "covN2" & fractionid == "solid" & pruid == 24)
d$Date <- as.Date(d$Date)
stopifnot(nrow(d) > 0L, !anyNA(d$Date))
# Calendrier lundi–dimanche, semaines des dates extrêmes incluses.
d$lundi <- d$Date - ((as.POSIXlt(d$Date)$wday + 6L) %% 7L)
calendrier <- seq(min(d$lundi), max(d$lundi), by = "week")
n_lignes <- vapply(seq_along(calendrier), function(i)
    sum(d$lundi == calendrier[i]), integer(1))
n_valides <- vapply(seq_along(calendrier), function(i)
    sum(d$lundi == calendrier[i] & is.finite(d$viral_load)), integer(1))
audit <- data.frame(lundi = calendrier, lignes = n_lignes,
                    valeurs_numeriques = n_valides)
print(range(d$Date))
print(c(lignes = nrow(d), valeurs = sum(is.finite(d$viral_load)),
        semaines_attendues = nrow(audit),
        semaines_observees = sum(audit$valeurs_numeriques > 0)))
print(subset(audit, valeurs_numeriques == 0L))
write.csv(audit, "audit_hebdomadaire_R.csv", row.names = FALSE)
