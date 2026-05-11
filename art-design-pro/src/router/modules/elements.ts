import { AppRouteRecord } from '@/types/router'

export const elementsRoutes: AppRouteRecord = {
  path: '/elements',
  name: 'xElements',
  component: '/index/index',
  meta: {
    title: 'menus.elements.title',
    icon: 'ri:apps-2-add-line'
  },
  children: [
    {
      path: 'icon',
      name: 'xIcon',
      component: '/elements/icon',
      meta: {
        title: 'menus.elements.icon',
        icon: 'ri:palette-line',
        keepAlive: true
      }
    },
    {
      path: 'forms',
      name: 'xForms',
      component: '/elements/forms',
      meta: {
        title: 'menus.examples.forms',
        icon: 'ri:table-view',
        keepAlive: true
      }
    },
    {
      path: 'form/search-bar',
      name: 'xSearchBar',
      component: '/elements/forms/search-bar',
      meta: {
        title: 'menus.examples.searchBar',
        icon: 'ri:table-line',
        keepAlive: true
      }
    },
    {
      path: 'wang-editor',
      name: 'xWangEditor',
      component: '/elements/wang-editor',
      meta: {
        title: 'menus.elements.wangEditor',
        icon: 'ri:t-box-line',
        keepAlive: true
      }
    },
    {
      path: 'context-menu',
      name: 'xContextMenu',
      component: '/elements/context-menu',
      meta: {
        title: 'menus.elements.contextMenu',
        icon: 'ri:menu-2-line',
        keepAlive: true
      }
    }
  ]
}
