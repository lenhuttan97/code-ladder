/* Small seek-free syntax tokenizer for the HyperFrames kit.
   Supports java, python and javascript. Colors live in kit.css as --syn-* tokens
   copied from VS Code Dark Modern (dark_plus.json), docs/video-style.md. */

(function (root, factory) {
  var api = factory();
  if (typeof module === "object" && module.exports) module.exports = api;
  if (root) root.HFSyntax = api;
})(typeof globalThis !== "undefined" ? globalThis : this, function () {
  "use strict";

  var ALIASES = {
    java: "java",
    python: "python",
    python3: "python",
    py: "python",
    javascript: "javascript",
    js: "javascript",
    node: "javascript",
    nodejs: "javascript",
  };

  function set(list) {
    var out = {};
    list.forEach(function (word) {
      out[word] = true;
    });
    return out;
  }

  var KEYWORDS = {
    java: set([
      "abstract", "boolean", "byte", "char", "class", "double", "enum", "extends",
      "final", "float", "implements", "instanceof", "int", "interface", "long",
      "native", "new", "package", "private", "protected", "public", "record",
      "sealed", "short", "static", "strictfp", "super", "synchronized", "this",
      "transient", "void", "volatile", "var", "permits", "true", "false", "null",
    ]),
    python: set([
      "def", "class", "lambda", "True", "False", "None", "global", "nonlocal",
    ]),
    javascript: set([
      "const", "let", "var", "function", "class", "extends", "new", "this",
      "super", "typeof", "instanceof", "delete", "void", "true", "false", "null",
      "undefined", "static", "get", "set",
    ]),
  };

  var CONTROL = {
    java: set([
      "assert", "break", "case", "catch", "continue", "default", "do", "else",
      "finally", "for", "if", "import", "return", "switch", "throw", "throws",
      "try", "while", "yield",
    ]),
    python: set([
      "and", "as", "assert", "async", "await", "break", "continue", "del",
      "elif", "else", "except", "finally", "for", "from", "if", "import", "in",
      "is", "not", "or", "pass", "raise", "return", "try", "while", "with",
      "yield",
    ]),
    javascript: set([
      "async", "await", "break", "case", "catch", "continue", "default", "do",
      "else", "export", "finally", "for", "from", "if", "import", "in", "of",
      "return", "switch", "throw", "try", "while", "yield",
    ]),
  };

  var TYPES = {
    java: set([
      "String", "System", "Integer", "Long", "Double", "Float", "Boolean",
      "Character", "Byte", "Short", "Object", "Math", "List", "Map", "Set",
      "ArrayList", "HashMap", "Exception", "RuntimeException", "Override",
    ]),
    python: set([
      "int", "str", "float", "bool", "list", "dict", "set", "tuple", "bytes",
      "object", "NoneType",
    ]),
    javascript: set([
      "Array", "Object", "String", "Number", "Boolean", "Promise", "Map", "Set",
      "Date", "Error", "RegExp", "JSON", "Math",
    ]),
  };

  // VS Code colors Python builtins as support.function (#DCDCAA), not type.
  var FUNCTIONS = {
    java: set([]),
    python: set([
      "abs", "all", "any", "ascii", "bin", "callable", "chr", "classmethod",
      "compile", "delattr", "dir", "divmod", "enumerate", "eval", "exec", "filter",
      "format", "getattr", "globals", "hasattr", "hash", "help", "hex", "id",
      "input", "isinstance", "issubclass", "iter", "len", "locals", "map", "max",
      "min", "next", "oct", "open", "ord", "pow", "print", "range", "repr",
      "reversed", "round", "setattr", "slice", "sorted", "staticmethod", "sum",
      "super", "vars", "zip", "__import__",
    ]),
    javascript: set([]),
  };

  function normalizeLang(lang) {
    var key = String(lang || "").toLowerCase();
    return ALIASES[key] || "java";
  }

  function detectLanguage(source, hint) {
    if (hint && ALIASES[String(hint).toLowerCase()]) return ALIASES[String(hint).toLowerCase()];
    var text = String(source || "");
    if (/^\s*(def |class |import |from .* import |print\(|if __name__)/m.test(text)) {
      return "python";
    }
    if (/\b(?:const|let|var|function)\b|=>|console\./.test(text)) {
      return "javascript";
    }
    return "java";
  }

  function escapeHtml(value) {
    return String(value)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  // Escape markup before scanning; quotes stay raw so string tokens still match.
  function escapeMarkup(value) {
    return String(value)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;");
  }

  function scan(text, lang) {
    var keywords = KEYWORDS[lang] || KEYWORDS.java;
    var controls = CONTROL[lang] || CONTROL.java;
    var types = TYPES[lang] || TYPES.java;
    var functions = FUNCTIONS[lang] || FUNCTIONS.java;
    var tokens = [];
    var i = 0;
    var n = text.length;

    function push(type, part) {
      if (!part) return;
      tokens.push({ type: type, text: part });
    }

    function pushDefault(part) {
      if (!part) return;
      var last = tokens[tokens.length - 1];
      if (last && last.type === "default") {
        last.text += part;
      } else {
        tokens.push({ type: "default", text: part });
      }
    }

    function scanString(start) {
      var quote = text.charAt(start);
      var j = start + 1;
      while (j < n) {
        var ch = text.charAt(j);
        if (ch === "\\") {
          j += 2;
          continue;
        }
        if (ch === quote) {
          j++;
          break;
        }
        if (ch === "\n" || ch === "\r") break;
        j++;
      }
      return j;
    }

    while (i < n) {
      var ch = text.charAt(i);

      if (lang === "python" && ch === "#") {
        var hashEnd = text.indexOf("\n", i);
        if (hashEnd === -1) hashEnd = n;
        push("comment", text.slice(i, hashEnd));
        i = hashEnd;
        continue;
      }

      if (lang !== "python" && ch === "/" && text.charAt(i + 1) === "/") {
        var lineEnd = text.indexOf("\n", i);
        if (lineEnd === -1) lineEnd = n;
        push("comment", text.slice(i, lineEnd));
        i = lineEnd;
        continue;
      }

      if (lang !== "python" && ch === "/" && text.charAt(i + 1) === "*") {
        var blockEnd = text.indexOf("*/", i + 2);
        blockEnd = blockEnd === -1 ? n : blockEnd + 2;
        push("comment", text.slice(i, blockEnd));
        i = blockEnd;
        continue;
      }

      if (lang === "python" && /[rRbBfFuU]/.test(ch)) {
        var prevChar = i > 0 ? text.charAt(i - 1) : "";
        var prefix = /^(?:[rR][fFbB]?|[bB][rR]?|[fF][rR]?|[uU])(?=["'])/.exec(text.slice(i));
        if (prefix && !/[A-Za-z0-9_]/.test(prevChar)) {
          var quotedAt = i + prefix[0].length;
          var prefixedEnd = scanString(quotedAt);
          push("string", text.slice(i, prefixedEnd));
          i = prefixedEnd;
          continue;
        }
      }

      if (ch === '"' || ch === "'" || (lang === "javascript" && ch === "`")) {
        var stringEnd = scanString(i);
        push("string", text.slice(i, stringEnd));
        i = stringEnd;
        continue;
      }

      if (ch === "&") {
        var entity = /^&(?:amp|lt|gt|quot|#39);/.exec(text.slice(i));
        if (entity) {
          pushDefault(entity[0]);
          i += entity[0].length;
          continue;
        }
      }

      if (/[0-9]/.test(ch)) {
        var number = /^(?:0[xX][0-9a-fA-F]+|\d+(?:\.\d+)?(?:[eE][+-]?\d+)?)[fFdDlL]?/.exec(text.slice(i));
        if (number) {
          push("number", number[0]);
          i += number[0].length;
          continue;
        }
      }

      if (/[A-Za-z_$]/.test(ch)) {
        var ident = /^[A-Za-z_$][A-Za-z0-9_$]*/.exec(text.slice(i))[0];
        var end = i + ident.length;
        var next = end;
        while (next < n && /\s/.test(text.charAt(next))) next++;
        var type;
        if (controls[ident]) type = "control";
        else if (keywords[ident]) type = "keyword";
        else if (functions[ident]) type = "function";
        else if (/^[A-Z][A-Z0-9_]*$/.test(ident)) type = "constant";
        else if (types[ident] || /^[A-Z][A-Za-z0-9_]*$/.test(ident)) type = "type";
        else if (text.charAt(next) === "(") type = "function";
        else type = "variable";
        push(type, ident);
        i = end;
        continue;
      }

      pushDefault(ch);
      i++;
    }

    return tokens;
  }

  function tokenize(source, lang) {
    return scan(String(source || ""), normalizeLang(lang));
  }

  function highlight(source, lang) {
    var safe = escapeMarkup(source);
    return scan(safe, normalizeLang(lang))
      .map(function (token) {
        var body = token.text.replace(/"/g, "&quot;").replace(/'/g, "&#39;");
        return '<span class="tok-' + token.type + '">' + body + "</span>";
      })
      .join("");
  }

  return {
    normalizeLang: normalizeLang,
    detectLanguage: detectLanguage,
    escapeHtml: escapeHtml,
    tokenize: tokenize,
    highlight: highlight,
  };
});
