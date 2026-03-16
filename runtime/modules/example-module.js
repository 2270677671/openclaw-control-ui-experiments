export function createExampleModule() {
  return {
    id: 'example-module',
    title: 'Example Module',
    enabledByDefault: false,
    mount(ctx) {
      console.log('[control-ui-experiments] mount example-module', ctx);
      return () => {
        console.log('[control-ui-experiments] unmount example-module');
      };
    },
  };
}
