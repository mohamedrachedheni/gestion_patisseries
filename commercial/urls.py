from django.urls import path

from . import views

app_name = 'commercial'

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),

    # Tournée du jour
    path('tournee-du-jour/', views.TourneeDuJourView.as_view(), name='tournee-du-jour'),
    path('tournee-du-jour/compte-rendu/', views.CompteRenduVisiteCreateView.as_view(), name='compte-rendu-visite-create'),

    # Clients
    path('clients/',                          views.ClientListView.as_view(),        name='client-list'),
    path('clients/nouveau/',                  views.ClientCreateView.as_view(),      name='client-create'),
    path('clients/sans-bon-livraison/',       views.ClientSansBLListView.as_view(),  name='client-sans-bl-list'),
    path('clients/adherence-visites/',        views.ClientAdherenceVisitesListView.as_view(), name='client-adherence-visites'),
    path('clients/adherence-visites/graphique/', views.ClientAdherenceGraphiqueView.as_view(), name='client-adherence-graphique'),
    path('clients/impayes/',                  views.ClientImpayesListView.as_view(), name='client-impayes-list'),
    path('clients/<hashid:pk>/impayes-detail-popup/', views.ClientImpayesDetailPopupView.as_view(), name='client-impayes-detail-popup'),
    path('clients/derive/',                   views.ClientDeriveListView.as_view(), name='client-derive-list'),
    path('clients/<hashid:pk>/',              views.ClientDetailView.as_view(),      name='client-detail'),
    path('clients/<hashid:pk>/modifier/',     views.ClientUpdateView.as_view(),      name='client-update'),
    path('clients/<hashid:pk>/supprimer/',    views.ClientDeleteView.as_view(),      name='client-delete'),

    # Zones
    path('zones/nouveau/', views.ZoneCreateView.as_view(), name='zone-create'),

    # Bons de livraison
    path('bons-livraison/',                     views.BonLivraisonListView.as_view(),         name='bon-livraison-list'),
    path('bons-livraison/nouveau/',             views.BonLivraisonCreateView.as_view(),       name='bon-livraison-create'),
    path('bons-livraison/numero-suivant/',      views.BonLivraisonNumeroSuivantView.as_view(), name='bon-livraison-numero-suivant'),
    path('bons-livraison/valeurs-defaut/',      views.BonLivraisonDefaultsView.as_view(),     name='bon-livraison-defaults'),
    path('bons-livraison/<hashid:pk>/',         views.BonLivraisonDetailView.as_view(),       name='bon-livraison-detail'),
    path('bons-livraison/<hashid:pk>/modifier/', views.BonLivraisonUpdateView.as_view(),      name='bon-livraison-update'),
    path('bons-livraison/<hashid:pk>/supprimer/', views.BonLivraisonDeleteView.as_view(),     name='bon-livraison-delete'),
    path('bons-livraison/<hashid:pk>/etat-pdf/', views.BonLivraisonPdfView.as_view(),         name='bon-livraison-pdf'),

    # Ventes
    path('ventes/',                          views.VenteListView.as_view(),         name='vente-list'),
    path('ventes/nouveau/',                  views.VenteCreateView.as_view(),       name='vente-create'),
    path('ventes/numero-suivant/',            views.VenteNumeroSuivantView.as_view(), name='vente-numero-suivant'),
    path('ventes/valeurs-defaut/',           views.VenteDefaultsView.as_view(),     name='vente-defaults'),
    path('ventes/<hashid:pk>/etat-pdf/',     views.VentePdfView.as_view(),          name='vente-pdf'),
    path('ventes/<hashid:pk>/supprimer/',    views.VenteDeleteView.as_view(),       name='vente-delete'),
    path('ventes/<hashid:pk>/historique/',   views.VenteHistoriquePopupView.as_view(), name='vente-historique-popup'),
    path('ventes/<hashid:pk>/modifier/',     views.VenteUpdateView.as_view(),       name='vente-update'),

    # Bons de sortie
    path('bons-sortie/',                          views.BonSortieListView.as_view(),        name='bon-sortie-list'),
    path('bons-sortie/nouveau/',                  views.BonSortieCreateView.as_view(),      name='bon-sortie-create'),
    path('bons-sortie/valeurs-defaut/',           views.BonSortieDefaultsView.as_view(),    name='bon-sortie-defaults'),
    path('bons-sortie/derniers-livres/',          views.BonSortieDerniersLivresView.as_view(), name='bon-sortie-derniers-livres'),
    path('bons-sortie/<hashid:pk>/detail-popup/', views.BonSortieDetailPopupView.as_view(), name='bon-sortie-detail-popup'),
    path('bons-sortie/<hashid:pk>/modifier/',     views.BonSortieUpdateView.as_view(),      name='bon-sortie-update'),
    path('bons-sortie/<hashid:pk>/supprimer/',    views.BonSortieDeleteView.as_view(),      name='bon-sortie-delete'),

    # Bons de restitution
    path('bons-restitution/',                          views.BonRestitutionListView.as_view(),        name='bon-restitution-list'),
    path('bons-restitution/nouveau/',                  views.BonRestitutionCreateView.as_view(),       name='bon-restitution-create'),
    path('bons-restitution/valeurs-defaut/',           views.BonRestitutionDefaultsView.as_view(),      name='bon-restitution-defaults'),
    path('bons-restitution/<hashid:pk>/detail-popup/', views.BonRestitutionDetailPopupView.as_view(),  name='bon-restitution-detail-popup'),
    path('bons-restitution/<hashid:pk>/modifier/',     views.BonRestitutionUpdateView.as_view(),       name='bon-restitution-update'),
    path('bons-restitution/<hashid:pk>/supprimer/',    views.BonRestitutionDeleteView.as_view(),       name='bon-restitution-delete'),

    # Historique stock initial (mises à jour des stocks commerciaux)
    path('mises-a-jour-stock/',                        views.HistoriqueStockInitialListView.as_view(),        name='historique-stock-initial-list'),
    path('mises-a-jour-stock/nouveau/',                views.HistoriqueStockInitialCreateView.as_view(),      name='historique-stock-initial-create'),
    path('mises-a-jour-stock/valeurs-defaut/',         views.HistoriqueStockInitialDefaultsView.as_view(),    name='historique-stock-initial-defaults'),
    path('mises-a-jour-stock/<hashid:pk>/detail-popup/', views.HistoriqueStockInitialDetailPopupView.as_view(), name='historique-stock-initial-detail-popup'),

    # Stock commercial actuel
    path('stock-actuel/',                        views.StockCommercialActuelView.as_view(),        name='stock-commercial-actuel'),
    path('stock-actuel/bons-sortie-popup/',      views.BonSortieNonSoldesPopupView.as_view(),      name='stock-actuel-bon-sortie-popup'),
    path('stock-actuel/bons-restitution-popup/', views.BonRestitutionNonSoldesPopupView.as_view(), name='stock-actuel-bon-restitution-popup'),
    path('stock-actuel/bons-livraison-popup/',   views.BonLivraisonNonSoldesPopupView.as_view(),   name='stock-actuel-bon-livraison-popup'),

    # Fournisseurs
    path('fournisseurs/',                       views.FournisseurListView.as_view(),   name='fournisseur-list'),
    path('fournisseurs/nouveau/',               views.FournisseurCreateView.as_view(), name='fournisseur-create'),
    path('fournisseurs/<hashid:pk>/',           views.FournisseurDetailView.as_view(), name='fournisseur-detail'),
    path('fournisseurs/<hashid:pk>/modifier/',  views.FournisseurUpdateView.as_view(), name='fournisseur-update'),
    path('fournisseurs/<hashid:pk>/supprimer/', views.FournisseurDeleteView.as_view(), name='fournisseur-delete'),

    # Achats
    path('achats/',                        views.AchatListView.as_view(),          name='achat-list'),
    path('achats/lignes/',                 views.AchatDetailleListView.as_view(),  name='achat-ligne-list'),
    path('achats/matieres-sans-achat/',    views.AchatMatieresSansAchatView.as_view(), name='mp-jamais-achetee'),
    path('achats/recettes-sans-achat/',    views.AchatRecetteMatieresSansAchatView.as_view(), name='mp-recette-jamais-achetee'),
    path('achats/nouveau/',             views.AchatCreateView.as_view(),        name='achat-create'),
    path('achats/numero-suivant/',         views.AchatNumeroSuivantView.as_view(), name='achat-numero-suivant'),
    path('achats/<hashid:pk>/',            views.AchatDetailView.as_view(),        name='achat-detail'),
    path('achats/<hashid:pk>/supprimer/',  views.AchatDeleteView.as_view(),        name='achat-delete'),
    path('achats/<hashid:pk>/modifier/',   views.AchatUpdateView.as_view(),        name='achat-update'),

    # Dépenses
    path('depenses/',                        views.DepenseListView.as_view(),          name='depense-list'),
    path('depenses/nouveau/',                views.DepenseCreateView.as_view(),        name='depense-create'),
    path('depenses/numero-suivant/',         views.DepenseNumeroSuivantView.as_view(), name='depense-numero-suivant'),
    path('depenses/<hashid:pk>/',            views.DepenseDetailView.as_view(),        name='depense-detail'),
    path('depenses/<hashid:pk>/modifier/',   views.DepenseUpdateView.as_view(),        name='depense-update'),
    path('depenses/<hashid:pk>/supprimer/',  views.DepenseDeleteView.as_view(),        name='depense-delete'),

    # Agenda
    path('agenda/',                     views.AgendaListView.as_view(),   name='agenda-list'),
    path('agenda/ajouter/',             views.AgendaCreateView.as_view(), name='agenda-create'),
    path('agenda/tout-enregistrer/',    views.AgendaSaveAllView.as_view(), name='agenda-save-all'),
    path('agenda/<hashid:pk>/modifier/', views.AgendaUpdateView.as_view(), name='agenda-update'),
    path('agenda/<hashid:pk>/supprimer/', views.AgendaDeleteView.as_view(), name='agenda-delete'),
]
