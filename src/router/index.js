import {
  createRouter,
  createWebHistory
} from 'vue-router'

import HomeView from '../views/HomeView.vue'
import LoginView from '../views/LoginView.vue'
import AboutView from '../views/AboutView.vue'
import AccessDeniedView from '../views/AccessDeniedView.vue'
import FirebaseSigninView from '@/views/FirebaseSigninView.vue'
import FirebaseRegisterView from '@/views/FirebaseRegisterView.vue'
import AddBookView from '../views/AddBookView.vue'
import EditBookView from '../views/EditBookView.vue'
import WeatherView from '../views/WeatherView.vue'
import CountBookAPI from '../views/CountBookAPI.vue';
import GetAllBookAPI from '../views/GetAllBookAPI.vue';
import GetBookCountView from '../views/GetBookCountView.vue';
import BookShopView from '../views/BookShopView.vue';

import { useAuth } from '../auth'

const router = createRouter({
  history: createWebHistory(
    import.meta.env.BASE_URL
  ),

  routes: [
    {
      path: '/',
      name: 'home',
      component: HomeView
    },
    {
      path: '/login',
      name: 'login',
      component: LoginView
    },
    {
      path: '/about',
      name: 'about',
      component: AboutView,
      meta: {
        requiresAuth: true
      }
    },
    {
      path: '/access-denied',
      name: 'access-denied',
      component: AccessDeniedView
    },
    {
      path: '/:pathMatch(.*)*',
      redirect: '/'
    },
    {
        path: '/FireLogin',
        name: 'FireLogin',
        component: FirebaseSigninView
    },
    {
        path: '/FireRegister',
        name: 'FireRegister',
        component: FirebaseRegisterView
    },
    {
        path: '/addbook',
        name: 'AddBook',
        component: AddBookView
    },
    {
        path: '/editbook/:id',
        name: 'EditBook',
        component: EditBookView
    },
    {
      path: '/WeatherCheck',
      name: 'WeatherView',
      component: WeatherView
    },
    {
      path: '/CountBookAPI',
      name: 'CountBookAPI',
      component: CountBookAPI
    },
    {
      path: '/GetAllBookAPI',
      name: 'GetAllBookAPI',
      component: GetAllBookAPI
    },
    {
      path: '/GetBookCount',
      name: 'GetBookCount',
      component: GetBookCountView
    },
    {
      path: '/BookShop',
      name: 'BookShop',
      component: BookShopView
    }
  ],

  scrollBehavior() {
    return {
      top: 0
    }
  }
})

router.beforeEach((to) => {
  const { isAuthenticated } = useAuth()

  if (
    to.meta.requiresAuth &&
    !isAuthenticated.value
  ) {
    return {
      name: 'access-denied',
      query: {
        redirect: to.fullPath
      }
    }
  }

  if (
    to.name === 'login' &&
    isAuthenticated.value
  ) {
    return {
      name: 'about'
    }
  }

  return true
})

export default router