from rest_framework.routers import DefaultRouter
from.views import *
router=DefaultRouter()

router.register("profile",StudentViewSet,basename="profile")
router.register("documents",DocumentsViewSet,basename="documents")

urlpatterns=router.urls