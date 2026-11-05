function lancerLeCalcul() {
  console.log("Début du calcul...");
  // Erreur volontaire : on appelle une fonction qui n'existe pas
  const resultat = fonctionQuiNExistePas();
  console.log(resultat);
}

document.getElementById("btn-error").addEventListener("click", lancerLeCalcul);