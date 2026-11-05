function lancerLeCalcul() {
  console.log("Début du calcul...");
  // Erreur volontaire
  const resultat = 10 / 0;
  console.log(resultat);
}

document.getElementById("btn-error").addEventListener("click", lancerLeCalcul);