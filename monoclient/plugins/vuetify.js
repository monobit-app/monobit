import '@mdi/font/css/materialdesignicons.css'
import 'vuetify/styles'
import '@/styles/global.css'

import { createVuetify } from 'vuetify'

export default createVuetify({
  theme: {
    defaultTheme: 'dark',
  },
  defaults: {
    // applied to every component that supports a density prop
    // (buttons, inputs, lists, cards, tables, ...)
    global: {
      density: 'compact',
    },
  },
})
