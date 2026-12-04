import axios from "axios";

// Création d'une instance Axios personnalisée.
// Toutes les requêtes faites avec cette instance auront cette configuration de base.
const axiosInstance = axios.create({
    baseURL: "http://127.0.0.1:8000/api/", // L'URL de base de notre API Django
    timeout: 5000, // La requête sera annulée si elle prend plus de 5 secondes
    headers: {
        "Content-Type": "application/json",
        Accept: "application/json",
    },
});

// ===================================================================
// =================== INTERCEPTEUR DE REQUETE =======================
// ===================================================================
// Cet intercepteur s'exécute AVANT chaque requête envoyée.
axiosInstance.interceptors.request.use(
    // Cette fonction est appelée si la configuration de la requête est valide.
    (config) => {
        // On récupère l'access token depuis le localStorage.
        // Dans une application réelle, cela pourrait venir d'un store (Redux) ou d'un cookie.
        const accessToken = localStorage.getItem("access_token");

        // S'il y a un token, on l'ajoute à l'en-tête 'Authorization'.
        if (accessToken) {
            config.headers["Authorization"] = `Bearer ${accessToken}`;
        }

        // Il est crucial de retourner l'objet 'config' pour que la requête puisse continuer.
        return config;
    },
    // Cette fonction est appelée s'il y a une erreur dans la configuration de la requête.
    (error) => {
        // On laisse l'erreur se propager pour qu'elle puisse être traitée ailleurs.
        return Promise.reject(error);
    },
);

// ===================================================================
// =================== INTERCEPTEUR DE REPONSE =======================
// ===================================================================
// Cet intercepteur s'exécute APRÈS avoir reçu une réponse.
axiosInstance.interceptors.response.use(
    // Cette fonction est appelée pour toutes les réponses avec un code de statut 2xx.
    // On ne fait rien de spécial, on laisse simplement la réponse passer.
    (response) => response,

    // Cette fonction est appelée pour toutes les réponses avec un code d'erreur (hors 2xx).
    async (error) => {
        // On récupère la requête originale qui a échoué.
        const originalRequest = error.config;

        // On vérifie si l'erreur est bien une erreur 401 (Unauthorized)
        // et si la requête n'est pas une nouvelle tentative (pour éviter une boucle infinie).
        // `originalRequest._retry` est une propriété personnalisée que nous ajoutons.
        if (error.response.status === 401 && !originalRequest._retry) {
            // On marque cette requête comme une nouvelle tentative.
            originalRequest._retry = true;

            try {
                // On récupère le refresh token.
                const refreshToken = localStorage.getItem("refresh_token");

                if (!refreshToken) {
                    console.error("Refresh token non trouvé, déconnexion.");
                    // Rediriger vers la page de connexion
                    window.location.href = "/login";
                    return Promise.reject(error);
                }

                // On envoie la requête de rafraîchissement.
                const response = await axios.post(
                    "http://127.0.0.1:8000/api/token/refresh/",
                    {
                        refresh: refreshToken,
                    },
                );

                // On obtient le nouvel access token.
                const newAccessToken = response.data.access;

                // On met à jour le token dans notre stockage.
                localStorage.setItem("access_token", newAccessToken);

                // On met à jour l'en-tête de la requête originale avec le nouveau token.
                axiosInstance.defaults.headers.common["Authorization"] =
                    `Bearer ${newAccessToken}`;
                originalRequest.headers["Authorization"] =
                    `Bearer ${newAccessToken}`;

                // On relance la requête originale avec la nouvelle configuration.
                return axiosInstance(originalRequest);
            } catch (refreshError) {
                // Si le rafraîchissement échoue (ex: refresh token expiré), on déconnecte l'utilisateur.
                console.error(
                    "Impossible de rafraîchir le token:",
                    refreshError,
                );
                localStorage.removeItem("access_token");
                localStorage.removeItem("refresh_token");

                // Rediriger vers la page de connexion
                window.location.href = "/login";

                return Promise.reject(refreshError);
            }
        }

        // Pour toutes les autres erreurs, on laisse l'erreur se propager.
        return Promise.reject(error);
    },
);

// On exporte l'instance configurée pour l'utiliser dans toute l'application.
export default axiosInstance;
