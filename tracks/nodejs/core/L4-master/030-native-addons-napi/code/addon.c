#include <node_api.h>
#include <stdint.h>

static napi_value Throw(napi_env env, const char *message) {
  napi_throw_type_error(env, "ERR_INVALID_ARG", message);
  return NULL;
}

// countPrimes(limit): how many primes are below limit?
static napi_value CountPrimes(napi_env env, napi_callback_info info) {
  size_t argc = 1;
  napi_value args[1];
  if (napi_get_cb_info(env, info, &argc, args, NULL, NULL) != napi_ok || argc < 1)
    return Throw(env, "limit is required");

  napi_valuetype type;
  napi_typeof(env, args[0], &type);
  if (type != napi_number) return Throw(env, "limit must be a number");

  uint32_t limit;
  napi_get_value_uint32(env, args[0], &limit);

  uint32_t count = 0;
  for (uint32_t n = 2; n < limit; n++) {
    int prime = 1;
    for (uint32_t d = 2; (uint64_t)d * d <= n; d++) {
      if (n % d == 0) { prime = 0; break; }
    }
    count += prime;
  }

  napi_value result;
  napi_create_uint32(env, count, &result);
  return result;
}

NAPI_MODULE_INIT() {
  napi_value function;
  napi_create_function(env, "countPrimes", NAPI_AUTO_LENGTH, CountPrimes, NULL, &function);
  napi_set_named_property(env, exports, "countPrimes", function);
  return exports;
}
